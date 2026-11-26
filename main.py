"""The Self-Checkout Is Judging You — entry for make.fun.

Writes one line to /output/entry.txt.
"""
import os

# The checkout's verdict: twelve yoghurts, no shame, and the whole queue saw it.
TEXT = "Twelve yoghurts and nothing else. Bold choice. I have seen your basket, and frankly, so has the entire queue behind you."

def write_entry():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")

def main():
    write_entry()

if __name__ == "__main__":
    main()
