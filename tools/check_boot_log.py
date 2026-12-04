#!/usr/bin/env python3
"""Assert that a device boot log reached a usable game frame.

Usage: tools/check_boot_log.py port/log.txt
Exit 0 only when the log shows a renderer, Vulkan driver, BC decision and at
least one presented frame, with no "no new frames" watchdog.
"""
import re
import sys

if len(sys.argv) != 2:
    sys.exit("usage: tools/check_boot_log.py <port/log.txt>")

text = open(sys.argv[1], encoding="utf-8", errors="replace").read()
errors = []

if "renderer: dxvk" not in text and "renderer: aot" not in text:
    errors.append("no renderer line")
if "BC texture emulation" not in text:
    errors.append("no BC texture emulation decision")
if not re.search(r"driver: (system|ACTIVE)", text):
    errors.append("no Vulkan driver verdict")
if not re.search(r"Vulkan: \d+\.\d+", text):
    errors.append("no Vulkan version")
if not re.search(r"^pf \d+:", text, re.M):
    errors.append("no presented frame")
if re.search(r"watchdog \d+s: frames \d+ \(no new frames\)", text):
    errors.append("watchdog reported no new frames")

for e in errors:
    print("FAIL:", e)
if errors:
    sys.exit(1)
print("OK: boot log reached a presented frame with a Vulkan driver")
