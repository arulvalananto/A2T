#!/usr/bin/env python3
"""
Test script to verify the audio-to-text converter installation
"""

import sys
import subprocess
import importlib


def check_imports():
    """Check if all required packages are installed."""
    required_packages = ["whisper", "click", "tqdm"]
    missing_packages = []

    print("🔍 Checking required packages...")

    for package in required_packages:
        try:
            importlib.import_module(package)
            print(f"✅ {package} - OK")
        except ImportError:
            print(f"❌ {package} - Missing")
            missing_packages.append(package)

    return len(missing_packages) == 0


def check_ffmpeg():
    """Check if FFmpeg is available."""
    print("\n🔍 Checking FFmpeg...")
    try:
        result = subprocess.run(["ffmpeg", "-version"], capture_output=True, text=True)
        if result.returncode == 0:
            print("✅ FFmpeg - OK")
            return True
        else:
            print("❌ FFmpeg - Error running command")
            return False
    except FileNotFoundError:
        print("❌ FFmpeg - Not found")
        print(
            "   Install with: brew install ffmpeg (macOS) or sudo apt install ffmpeg (Linux)"
        )
        return False


def test_whisper():
    """Test if Whisper can load a model."""
    print("\n🔍 Testing Whisper model loading...")
    try:
        import whisper

        print("   Loading tiny model (fastest test)...")
        model = whisper.load_model("tiny")
        print("✅ Whisper - OK (tiny model loaded successfully)")
        return True
    except Exception as e:
        print(f"❌ Whisper - Error: {e}")
        return False


def main():
    """Run all tests."""
    print("🧪 Audio-to-Text Converter - Installation Test")
    print("=" * 50)

    all_good = True

    # Check package imports
    if not check_imports():
        all_good = False

    # Check FFmpeg
    if not check_ffmpeg():
        all_good = False

    # Test Whisper
    if not test_whisper():
        all_good = False

    print("\n" + "=" * 50)
    if all_good:
        print("🎉 All tests passed! Your installation is ready.")
        print("\nYou can now use the audio-to-text converter:")
        print("   python audio_to_text.py --help")
    else:
        print("⚠️  Some tests failed. Please check the installation.")
        print("\nTo fix issues:")
        print("1. Ensure virtual environment is activated: source venv/bin/activate")
        print("2. Install dependencies: pip install -r requirements.txt")
        print("3. Install FFmpeg if missing")

    return 0 if all_good else 1


if __name__ == "__main__":
    sys.exit(main())
