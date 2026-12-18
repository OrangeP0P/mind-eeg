"""Run from the repository root with: python examples/inference.py"""

from pathlib import Path
import sys

import torch

ROOT = Path(__file__).resolve().parents[1]
if __name__ == "__main__" and not __package__:
    sys.path.insert(0, str(ROOT))

from models import MIND


def main():
    model = MIND.from_pretrained(ROOT / "Weights/mind-base.safetensors", variant="base")

    # One 4-second window at 200 Hz. Channel names follow the tensor's second axis.
    channels = ["C3", "Cz", "C4"]
    eeg = torch.randn(1, len(channels), 800, generator=torch.Generator().manual_seed(42))

    with torch.inference_mode():
        features = model.extract_features(eeg, channels)
        # Use the encoder output directly when you need individual patch tokens.
        tokens = model(eeg, channels)
    print("Window features:", features.shape)  # [1, 512]
    print("Patch tokens:", tokens.shape)        # [1, 12, 512]


if __name__ == "__main__":
    main()
