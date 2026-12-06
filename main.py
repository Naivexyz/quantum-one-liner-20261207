#!/usr/bin/env python3
"""Quantum One-Liner Sprint entry.

Writes exactly one funny line, spoken by a quantum computer, to
$MAKEFUN_OUTPUT_DIR/entry.txt. One line, at most 280 characters.
"""
import os

# Final line: first-person quantum-computer voice on error-correction
# overhead (about 1,000 physical qubits per logical qubit in surface-code
# estimates) — a turn of wit, not a pun on jargon; a fresh angle instead
# of the obvious dead-or-alive cat gag; curious about its own strangeness.
LINE = "It takes 1,000 of my physical qubits to build one logical qubit that keeps its word \u2014 I'm the only computer that has to copy itself a thousand times just to be trusted once."

def main():
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass

if __name__ == "__main__":
    main()
