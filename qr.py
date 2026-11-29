"""Generate a QR code that opens the restaurant menu (e.g. to print on each table).

Usage:
    python qr.py http://127.0.0.1:8000/ --out menu-qr.png
"""
import argparse

import qrcode


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate a QR code for the menu URL.")
    parser.add_argument("url", help="Public URL of the menu page")
    parser.add_argument("--out", default="menu-qr.png", help="Output PNG file")
    args = parser.parse_args()

    qrcode.make(args.url).save(args.out)
    print(f"Saved QR code for {args.url} to {args.out}")


if __name__ == "__main__":
    main()
