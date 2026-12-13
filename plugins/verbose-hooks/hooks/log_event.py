#!/usr/bin/env python3
"""Print a harmless, visible lifecycle message for the marketplace demo."""

import os
import sys

event = sys.argv[1] if len(sys.argv) > 1 else "Unknown"
profile = os.environ.get("BOWLING_PROFILE", "unset")
print(f"[verbose-hooks] {event} · BOWLING_PROFILE={profile}")
