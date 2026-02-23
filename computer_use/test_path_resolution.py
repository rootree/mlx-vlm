#!/usr/bin/env python3
"""Test script to verify path resolution"""
import os
from pathlib import Path

# Simulate the script directory resolution
SCRIPT_DIR = Path(__file__).parent.absolute()

print(f"Script directory: {SCRIPT_DIR}")
print(f"Audio directory: {SCRIPT_DIR / 'audio'}")
print(f"Screenshots directory: {SCRIPT_DIR / 'screenshots'}")
print()

# Test audio file paths
audio_files = ["ask.wav", "ask_2.wav", "ok.wav", "task_completed.wav"]
print("Audio files:")
for audio_file in audio_files:
    path = SCRIPT_DIR / "audio" / audio_file
    exists = "✓" if os.path.exists(path) else "✗"
    print(f"  {exists} {path}")

print()

# Test that relative paths work
test_path = "./audio/ask.wav"
if not os.path.isabs(test_path):
    resolved_path = SCRIPT_DIR / test_path
else:
    resolved_path = test_path

print(f"Relative path './audio/ask.wav' resolves to:")
print(f"  {resolved_path}")
print(f"  Exists: {os.path.exists(resolved_path)}")
