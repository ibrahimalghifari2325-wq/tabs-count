#!/usr/bin/env python3
"""Write the honest open-tab count to /output/entry.txt.

The count was verified, not guessed: the browser currently has no windows
open, so the honest number of open tabs is 0. One digit, one byte.
"""

import os

TABS_OPEN = "0"

# The bounty gates the count at 1-5 characters, digits only.
if not 1 <= len(TABS_OPEN) <= 5 or not TABS_OPEN.isdigit():
    raise SystemExit("count must be 1-5 digits")

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TABS_OPEN)
