# Audio to Text Converter

A simple command-line tool that converts audio files to text using OpenAI Whisper.

## 🚀 Quick Start

### Docker (Recommended - Works Anywhere!)

```bash
# One command setup and run - Docker handles everything!
./a2t audio.mp3

# With options
./a2t audio.wav --model large --format srt --verbose
```

### Traditional Python

```bash
# Local Python environment
./run.sh audio.mp3

# Or direct Python
python audio_to_text.py audio.mp3
```

### Python Package

```bash
# Install as system command
pip install .
audio-to-text audio.mp3
```

## ✨ Features

-   🎵 Supports multiple audio formats (MP3, WAV, M4A, FLAC, OGG, MP4, AVI, MOV, MKV)
-   🤖 Multiple Whisper model sizes (tiny, base, small, medium, large)
-   🌍 Auto language detection or manual language specification
-   📄 Multiple output formats (TXT, SRT, VTT)
-   💾 Saves output in the same directory as the source audio file
-   📊 Detailed progress and statistics
-   🛡️ Input validation and error handling
-   🐳 **Docker containerized for easy deployment anywhere**
-   📦 **Available as Python package with CLI commands**
-   🔧 **Makefile for automation and batch processing**

## 📁 Project Structure

```
A2V/
├── audio_to_text.py        # Main CLI application
├── a2t                     # Docker wrapper script (main entry point)
├── run.sh                  # Local Python environment runner
├── Dockerfile              # Container definition
├── docker-compose.yml      # Docker Compose configuration
├── entrypoint.sh           # Container entry point
├── setup.py                # Python package configuration
├── Makefile                # Automation commands
├── test_installation.py    # Installation verification script
├── create_test_audio.py    # Creates sample audio for testing
├── requirements.txt        # Python dependencies
├── README.md              # This file
├── DEPLOYMENT.md          # Comprehensive deployment guide
├── INSTALL.md             # Installation instructions
├── .gitignore             # Git ignore rules
├── .dockerignore          # Docker ignore rules
└── venv/                  # Python virtual environment
├── run.sh                  # Easy run script (activates venv automatically)
├── test_installation.py    # Installation verification script
├── create_test_audio.py    # Creates sample audio for testing
├── requirements.txt        # Python dependencies
├── README.md              # This file
├── .gitignore             # Git ignore rules
└── venv/                  # Python virtual environment
```

## 🔧 Installation

1. **Clone or download this project**

2. **Create and activate virtual environment:**

    ```bash
    python3 -m venv venv
    source venv/bin/activate  # On Windows: venv\Scripts\activate
    ```

3. **Install dependencies:**

    ```bash
    pip install -r requirements.txt
    ```

4. **Install FFmpeg (if not already installed):**

    ```bash
    # macOS
    brew install ffmpeg

    # Ubuntu/Debian
    sudo apt install ffmpeg

    # Windows
    # Download from https://ffmpeg.org/
    ```

5. **Test installation:**
    ```bash
    python test_installation.py
    ```

## 🎯 Usage

### Basic Usage

```bash
# Using the run script (recommended)
./run.sh audio.mp3

# Using Python directly (ensure venv is activated)
python audio_to_text.py audio.mp3
```

### Command Options

```bash
python audio_to_text.py [OPTIONS] AUDIO_FILE
```

**Options:**

-   `--model [tiny|base|small|medium|large]`: Whisper model size

    -   `tiny`: Fastest, least accurate (~39MB)
    -   `base`: Good balance (~74MB) **[DEFAULT]**
    -   `small`: Better accuracy (~244MB)
    -   `medium`: High accuracy (~769MB)
    -   `large`: Highest accuracy (~1550MB)

-   `--language TEXT`: Language code (e.g., en, es, fr, de)

    -   If not specified, language will be auto-detected

-   `--format [txt|srt|vtt]`: Output format

    -   `txt`: Plain text **[DEFAULT]**
    -   `srt`: SubRip subtitle format (with timestamps)
    -   `vtt`: WebVTT subtitle format (for web)

-   `--verbose`: Show detailed progress information

### 📚 Examples

1. **Basic transcription:**

    ```bash
    ./run.sh audio.mp3
    # Output: audio.txt
    ```

2. **High accuracy with large model:**

    ```bash
    ./run.sh --model large audio.mp3
    ```

3. **Spanish audio with SRT subtitles:**

    ```bash
    ./run.sh --language es --format srt podcast.mp3
    # Output: podcast.srt
    ```

4. **Verbose output with WebVTT format:**

    ```bash
    ./run.sh --model medium --format vtt --verbose interview.wav
    # Output: interview.vtt
    ```

5. **Processing multiple files:**
    ```bash
    for file in *.mp3; do
      ./run.sh --model small "$file"
    done
    ```

## 📤 Output

The transcribed text will be saved in the same directory as your audio file:

-   **Input:** `meeting.mp3`
-   **Output:**
    -   `meeting.txt` (with `--format txt`)
    -   `meeting.srt` (with `--format srt`)
    -   `meeting.vtt` (with `--format vtt`)

### Example Output Formats

**Plain Text (.txt):**

```
This is a sample transcription of the audio file. The text appears as a continuous paragraph without timestamps.
```

**SRT Subtitles (.srt):**

```
1
00:00:00,000 --> 00:00:03,500
This is a sample transcription

2
00:00:03,500 --> 00:00:07,200
of the audio file with timestamps.
```

**WebVTT (.vtt):**

```
WEBVTT

00:00:00.000 --> 00:00:03.500
This is a sample transcription

00:00:03.500 --> 00:00:07.200
of the audio file with timestamps.
```

## 🎵 Supported Audio Formats

| Format | Extension | Notes            |
| ------ | --------- | ---------------- |
| MP3    | `.mp3`    | Most common      |
| WAV    | `.wav`    | Uncompressed     |
| M4A    | `.m4a`    | Apple format     |
| FLAC   | `.flac`   | Lossless         |
| OGG    | `.ogg`    | Open source      |
| MP4    | `.mp4`    | Video with audio |
| AVI    | `.avi`    | Video with audio |
| MOV    | `.mov`    | QuickTime        |
| MKV    | `.mkv`    | Matroska         |

## 🤖 Model Performance Comparison

| Model  | Size    | Speed | Accuracy | Memory | Best For                  |
| ------ | ------- | ----- | -------- | ------ | ------------------------- |
| tiny   | 39 MB   | ~32x  | Basic    | ~390MB | Quick drafts, real-time   |
| base   | 74 MB   | ~16x  | Good     | ~550MB | General use **[DEFAULT]** |
| small  | 244 MB  | ~6x   | Better   | ~1GB   | Quality work              |
| medium | 769 MB  | ~2x   | High     | ~2.5GB | Professional use          |
| large  | 1550 MB | ~1x   | Highest  | ~4.5GB | Critical accuracy         |

_Speed is relative to large model on typical hardware_

## 💡 Tips & Best Practices

### For Best Results:

-   🎤 **High-quality audio**: Clear recording without background noise
-   🔊 **Appropriate volume**: Not too quiet or too loud
-   🗣️ **Clear speech**: Avoid mumbling or talking too fast
-   🤖 **Right model**: Use `large` for critical work, `base` for general use

### For Speed:

-   ⚡ Use `tiny` or `base` model for quick processing
-   📱 Process shorter audio segments if possible
-   💻 Close other memory-intensive applications

### For Subtitles:

-   📺 Use `--format srt` for video players
-   🌐 Use `--format vtt` for web applications
-   ⏱️ Timestamps are automatically generated

### Language Detection:

-   🌍 Let Whisper auto-detect for mixed content
-   🗨️ Specify `--language` for better accuracy with known language
-   📝 Check supported language codes: en, es, fr, de, it, pt, ru, ja, ko, zh, etc.

## 🔧 Troubleshooting

### Common Issues:

**FFmpeg not found:**

```bash
# Install FFmpeg
brew install ffmpeg  # macOS
sudo apt install ffmpeg  # Linux
```

**Memory errors:**

-   Use smaller model (`--model tiny` or `--model base`)
-   Process shorter audio files
-   Close other applications
-   Ensure sufficient RAM (4GB+ recommended for large model)

**Model download issues:**

-   Ensure stable internet connection
-   Models download automatically on first use
-   Check available disk space (up to 1.5GB for large model)

**Unsupported audio format:**

-   Convert to supported format using FFmpeg:
    ```bash
    ffmpeg -i input.webm output.mp3
    ```

**Import errors:**

-   Ensure virtual environment is activated:
    ```bash
    source venv/bin/activate
    ```
-   Reinstall dependencies:
    ```bash
    pip install -r requirements.txt
    ```

### Getting Help:

1. **Check installation:**

    ```bash
    python test_installation.py
    ```

2. **View help:**

    ```bash
    python audio_to_text.py --help
    ```

3. **Test with sample audio:**
    ```bash
    python create_test_audio.py
    ./run.sh sample_audio.wav
    ```

## 🌟 Advanced Usage

### Batch Processing:

```bash
# Process all MP3 files in a directory
for file in *.mp3; do
  echo "Processing $file..."
  ./run.sh --model base --verbose "$file"
done
```

### Integration with other tools:

```bash
# Download YouTube audio and transcribe
yt-dlp -x --audio-format mp3 "https://youtube.com/watch?v=..." -o "video.mp3"
./run.sh --model large --language en video.mp3
```

## 📝 Requirements

-   **Python**: 3.8 or higher
-   **FFmpeg**: For audio processing
-   **Internet**: For downloading models (first use only)
-   **Disk Space**:
    -   Minimum: 500MB (for tiny model)
    -   Recommended: 2GB (for multiple models)
-   **Memory**:
    -   Minimum: 2GB RAM
    -   Recommended: 4GB+ RAM (for large model)

## 📄 License

This project uses OpenAI Whisper, which is licensed under MIT License.

## 🤝 Contributing

Feel free to submit issues, feature requests, or pull requests to improve this tool!
