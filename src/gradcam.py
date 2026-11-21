"""Grad-CAM for the frozen-backbone/classifier layout used by T24."""

import torch
import torch.nn.functional as F


class ResNetGradCAM:
    """Compute a Grad-CAM map for a ResNet backbone and binary classifier."""

    def __init__(self, backbone, classifier, target_layer, device):
        self.backbone = backbone
        self.classifier = classifier
        self.device = device
        self.activations = None
        self.gradients = None
        self._hook = target_layer.register_forward_hook(self._save_activation)

    def _save_activation(self, _module, _inputs, output):
        self.activations = output
        output.register_hook(self._save_gradient)

    def _save_gradient(self, gradient):
        self.gradients = gradient

    def close(self):
        """Remove the forward hook when the analysis is finished."""
        self._hook.remove()

    def __call__(self, image):
        """Return the positive-class score and a normalized HxW heatmap."""
        self.backbone.eval()
        self.classifier.eval()
        self.backbone.zero_grad(set_to_none=True)
        self.classifier.zero_grad(set_to_none=True)

        image = image.to(self.device).unsqueeze(0).requires_grad_(True)
        logits = self.classifier(torch.flatten(self.backbone(image), 1))
        score_logit = logits[:, 1]
        score_logit.sum().backward()

        if self.activations is None or self.gradients is None:
            raise RuntimeError("Grad-CAM n'a pas récupéré les activations ou gradients.")

        weights = self.gradients.mean(dim=(2, 3), keepdim=True)
        cam = torch.relu((weights * self.activations).sum(dim=1, keepdim=True))
        cam = F.interpolate(cam, size=image.shape[-2:], mode="bilinear", align_corners=False)
        cam = cam.squeeze().detach().cpu()
        cam_min, cam_max = cam.min(), cam.max()
        cam = (cam - cam_min) / (cam_max - cam_min).clamp_min(1e-8)
        probability = torch.softmax(logits, dim=1)[:, 1]
        return float(probability.item()), cam.numpy()
