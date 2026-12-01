# The ReCharge: a rechargeable charger that charges itself overnight and leaves your batteries dead.
# Deterministic by design: the pitch is a fixed constant, so every run writes the same bytes.
"""Write the one-line useless-invention pitch to entry.txt.

The program writes a single deterministic pitch line (no trailing newline)
into entry.txt inside the output directory given by the MAKEFUN_OUTPUT_DIR
environment variable, defaulting to /output. It creates the output
directory if it does not exist. Only the Python standard library is used;
no network, no randomness, no file reads.
"""

import os

PITCH = (
    "Investors, meet the ReCharge: a charger that recharges itself "
    "overnight, arrives at work fully rested, and leaves your batteries "
    "exactly as dead as it found them."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()
