#!/bin/bash

# Audio to Text Converter - Easy Run Script
# This script activates the virtual environment and runs the audio-to-text converter

# Get the directory where this script is located
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# Activate virtual environment
source "$SCRIPT_DIR/venv/bin/activate"

# Run the audio-to-text converter with all passed arguments
python "$SCRIPT_DIR/audio_to_text.py" "$@"