#!/usr/bin/env python3
"""pixel-sort-art — sort pixels by hue/brightness/saturation for glitch effects."""
import argparse, sys, os
try:
    from PIL import Image
except ImportError:
    print("Install Pillow: pip install Pillow"); sys.exit(1)

from sorter import sort_image

def main():
    p = argparse.ArgumentParser(description="Pixel sort an image for glitch-art effects")
    p.add_argument("--input",  required=True, help="Input image path")
    p.add_argument("--output", default="output.png", help="Output image path")
    p.add_argument("--mode",   default="brightness", choices=["hue","brightness","saturation"])
    p.add_argument("--threshold", type=float, default=0.5)
    p.add_argument("--angle",  type=float, default=0.0)
    args = p.parse_args()
    img = Image.open(args.input).convert("RGB")
    result = sort_image(img, mode=args.mode, threshold=args.threshold, angle=args.angle)
    result.save(args.output)
    print(f"Saved to {args.output}")

if __name__ == "__main__":
    main()
