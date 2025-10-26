#!/usr/bin/env python3
"""
Create a simple test audio file for demonstration
"""

import numpy as np
import wave
import struct


def create_test_audio():
    """Create a simple test WAV file with speech-like content."""

    # Audio parameters
    sample_rate = 16000  # 16kHz sample rate (good for speech)
    duration = 3  # 3 seconds

    # Generate time array
    t = np.linspace(0, duration, int(sample_rate * duration), False)

    # Create a simple tone that sounds like speech
    # Mix of different frequencies to simulate speech patterns
    frequency1 = 440  # A note
    frequency2 = 220  # Lower frequency
    frequency3 = 880  # Higher frequency

    # Create the audio signal
    audio = (
        0.3 * np.sin(2 * np.pi * frequency1 * t)
        + 0.2 * np.sin(2 * np.pi * frequency2 * t)
        + 0.1 * np.sin(2 * np.pi * frequency3 * t)
    )

    # Add some noise to make it more realistic
    noise = 0.05 * np.random.normal(0, 1, len(audio))
    audio = audio + noise

    # Normalize to prevent clipping
    audio = audio / np.max(np.abs(audio))

    # Convert to 16-bit integers
    audio_int = (audio * 32767).astype(np.int16)

    # Write to WAV file
    with wave.open("sample_audio.wav", "w") as wav_file:
        wav_file.setnchannels(1)  # Mono
        wav_file.setsampwidth(2)  # 2 bytes per sample (16-bit)
        wav_file.setframerate(sample_rate)

        # Write the audio data
        for sample in audio_int:
            wav_file.writeframes(struct.pack("<h", sample))

    print("✅ Created sample_audio.wav (3 seconds, 16kHz, mono)")
    print("   This is a simple tone - for real testing, use actual speech audio")


if __name__ == "__main__":
    create_test_audio()
