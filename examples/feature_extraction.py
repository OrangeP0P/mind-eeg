"""Extract one feature vector per preprocessed EEG window in a NumPy file.

Example for a [windows, 3, samples] float array at 200 Hz:
    python examples/feature_extraction.py eeg.npy features.npy --channels C3 Cz C4

Use the original channel order. Bipolar names such as C3-A2 are supported.
For the paper's preprocessing, use 200 Hz EEG, a 0.5–99.5 Hz bandpass,
per-channel recording z-scores and clipping to [-15, 15] before windowing.
"""

import argparse
from pathlib import Path
import sys

import numpy as np
import torch

ROOT = Path(__file__).resolve().parents[1]
if __name__ == "__main__" and not __package__:
    sys.path.insert(0, str(ROOT))

from models import MIND, VARIANTS


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="Input .npy with shape [N, C, T] at 200 Hz.")
    parser.add_argument("output", type=Path, help="Output .npy with shape [N, embedding_dim].")
    parser.add_argument("--channels", nargs="+", required=True, help="Channel names in input order.")
    parser.add_argument("--channel-system", default="10-5")
    parser.add_argument("--variant", choices=VARIANTS, default="base")
    parser.add_argument("--checkpoint", type=Path, help="Defaults to Weights/mind-<variant>.safetensors.")
    parser.add_argument("--pooling", choices=("last", "last_avg"), default="last")
    parser.add_argument("--batch-size", type=int, default=8)
    parser.add_argument("--device", default="cpu", help="For example, cpu or cuda:0.")
    args = parser.parse_args()

    if args.batch_size < 1:
        parser.error("--batch-size must be positive")
    if args.output.suffix != ".npy" or args.output.exists():
        parser.error("Choose a new .npy output file.")
    windows = np.load(args.input, mmap_mode="r", allow_pickle=False)
    if windows.ndim != 3 or len(windows) == 0 or windows.shape[1] != len(args.channels):
        parser.error("Input must have shape [N, C, T] with N > 0 and one name for each channel.")

    checkpoint = args.checkpoint or ROOT / "Weights" / f"mind-{args.variant}.safetensors"
    model = MIND.from_pretrained(checkpoint, variant=args.variant).to(args.device)
    features = np.empty((len(windows), model.embed_dim), dtype=np.float32)
    with torch.inference_mode():
        for start in range(0, len(windows), args.batch_size):
            batch = slice(start, start + args.batch_size)
            eeg = torch.tensor(windows[batch], dtype=torch.float32, device=args.device)
            features[batch] = model.extract_features(
                eeg, args.channels, channel_system=args.channel_system, pooling=args.pooling
            ).cpu().numpy()

    with args.output.open("xb") as file:
        np.save(file, features, allow_pickle=False)
    print(f"Saved {features.shape} to {args.output}")


if __name__ == "__main__":
    main()
