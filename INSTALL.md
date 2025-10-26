# Installation instructions for different deployment methods

## Method 1: Docker Container (Recommended for portability)

### Prerequisites

-   Docker installed and running
-   Git (to clone the repository)

### Quick Start

```bash
# Clone the repository
git clone <repository-url>
cd A2V

# Run audio-to-text conversion (builds container automatically)
./a2t audio.mp3

# With options
./a2t audio.wav --model large --format srt
```

### Docker Commands

```bash
# Build the Docker image manually
docker build -t audio-to-text:latest .

# Run with Docker directly
docker run --rm -v "$(pwd):/audio" audio-to-text:latest audio.mp3

# Using docker-compose
docker-compose run --rm audio-to-text audio.mp3 --model base
```

### Docker Wrapper Usage

The `a2t` script is a convenient wrapper that handles Docker automatically:

```bash
# Basic usage
./a2t audio.mp3

# Show help
./a2t --help

# Rebuild image
./a2t --build

# Open interactive shell
./a2t --shell
```

## Method 2: Python Package Installation

### Global Installation

```bash
# Install from source
pip install .

# Install in development mode
pip install -e .

# Use as command
audio-to-text audio.mp3
# or
a2t-cli audio.mp3
```

### Virtual Environment Installation

```bash
# Create virtual environment
python3 -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install package
pip install .

# Use the tool
audio-to-text audio.mp3
```

## Method 3: Portable Executable (PyInstaller)

### Create Standalone Executable

```bash
# Install PyInstaller
pip install pyinstaller

# Create executable
pyinstaller --onefile --name a2t audio_to_text.py

# The executable will be in dist/a2t
./dist/a2t audio.mp3
```

## Method 4: System-wide Installation

### macOS/Linux - Add to PATH

```bash
# Copy the Docker wrapper to a directory in PATH
sudo cp a2t /usr/local/bin/
sudo chmod +x /usr/local/bin/a2t

# Now you can use it from anywhere
a2t ~/Music/audio.mp3
```

### Create Desktop Shortcut (GUI)

```bash
# Create desktop entry (Linux)
cat > ~/.local/share/applications/audio-to-text.desktop << EOF
[Desktop Entry]
Name=Audio to Text Converter
Comment=Convert audio files to text using AI
Exec=/path/to/A2V/a2t %f
Icon=audio-recorder
Terminal=true
Type=Application
Categories=AudioVideo;Audio;
MimeType=audio/mpeg;audio/wav;audio/x-m4a;
EOF
```

## Comparison of Methods

| Method         | Pros                           | Cons                  | Best For           |
| -------------- | ------------------------------ | --------------------- | ------------------ |
| Docker         | Portable, no dependency issues | Requires Docker       | Development, CI/CD |
| Python Package | Native performance             | Requires Python setup | Python developers  |
| Executable     | No dependencies                | Large file size       | End users          |
| System Install | Available anywhere             | Needs admin rights    | Regular users      |

## Troubleshooting

### Docker Issues

```bash
# Check Docker status
docker --version
docker info

# Rebuild image if issues
./a2t --build

# Check logs
docker logs audio-to-text-runner
```

### Python Package Issues

```bash
# Reinstall package
pip uninstall audio-to-text-converter
pip install .

# Check installation
which audio-to-text
audio-to-text --help
```

### FFmpeg Issues

```bash
# Docker: FFmpeg is included automatically
# Local: Install FFmpeg
brew install ffmpeg  # macOS
sudo apt install ffmpeg  # Ubuntu/Debian
```
