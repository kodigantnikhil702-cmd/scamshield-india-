"""CLI: python -m scamshield "your message here"  |  python -m scamshield --train"""
import sys

from .detector import analyze


def main():
    if len(sys.argv) < 2:
        print('Usage: python -m scamshield "message text"   or   python -m scamshield --train')
        return
    if sys.argv[1] == "--train":
        from .model import train
        train()
        return
    result = analyze(" ".join(sys.argv[1:]))
    print(f"Verdict : {result['verdict']}  (risk score {result['score']})")
    for reason in result["reasons"]:
        print(f" - {reason}")


if __name__ == "__main__":
    main()
