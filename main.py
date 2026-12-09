#!/usr/bin/env python3
"""Late Again entry.

Writes one line to /output/entry.txt: the excuse of a morning derailed by
a pair of shoes. One sentence, 111 characters, inside the 140-character cap.
"""
import os

TEXT = "I put my shoes on, took two steps, and realized I'd dressed the left foot twice, so I started the morning over."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
