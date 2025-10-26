#!/bin/bash

# Entrypoint script for Docker container
# This script handles the audio file processing inside the container

set -e

# Change to the audio directory where files are mounted
cd /audio

# Run the audio-to-text converter with all passed arguments
python /app/audio_to_text.py "$@"