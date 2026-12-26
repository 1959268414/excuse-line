#!/usr/bin/env python3
"""A funny excuse for dozing off in a meeting."""
import os
# Load-testing eyelids against the 3 p.m. agenda.
# A clean, everyday excuse for dozing off in a meeting.
line = "I wasn't asleep — I was load-testing my eyelids against the 3 p.m. agenda, and they buckled."
# The excuse is written to this directory.
out_dir = "/output"
# The excuse creates the place it gets written to.
os.makedirs(out_dir, exist_ok=True)
# The excuse goes in the file entry.txt.
path = os.path.join(out_dir, "entry.txt")
# The excuse is written here.
with open(path, "w", encoding="utf-8") as f:
    f.write(line)
    f.write("\n")
print(line)
