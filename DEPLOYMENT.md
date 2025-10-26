# 🚀 Audio-to-Text Converter - Deployment Guide

This guide shows you multiple ways to deploy and use the Audio-to-Text converter anywhere.

## 🐳 Method 1: Docker Container (Recommended)

**Best for**: Portability, consistency across environments, no dependency management

### Quick Start

```bash
# Build and run in one command
./a2t audio.mp3

# The script automatically:
# 1. Checks if Docker is running
# 2. Builds the image (first time only)
# 3. Runs the conversion
# 4. Saves output in same directory as input
```

### Advanced Docker Usage

```bash
# Rebuild image (after code changes)
./a2t --build

# Open interactive shell in container
./a2t --shell

# Use with different models and formats
./a2t audio.wav --model large --format srt --verbose

# Process file in different directory
./a2t /path/to/audio/file.mp3
```

### Manual Docker Commands

```bash
# Build image
docker build -t audio-to-text:latest .

# Run conversion
docker run --rm -v "$(pwd):/audio" audio-to-text:latest audio.mp3

# Run with options
docker run --rm -v "/path/to/files:/audio" audio-to-text:latest \
  audio.mp3 --model large --format srt
```

## 📦 Method 2: Python Package

**Best for**: Python developers, integration with other Python tools

### Install as Package

```bash
# Install from source
pip install .

# Use anywhere as command
audio-to-text audio.mp3
# or
a2t-cli audio.mp3

# Install in development mode (for modifications)
pip install -e .
```

### Usage as Python Module

```python
# Import and use in Python code
from audio_to_text import transcribe_audio

# Use programmatically
result = transcribe_audio(['audio.mp3', '--model', 'base'])
```

## 🗂️ Method 3: Standalone Executable

**Best for**: End users, systems without Python/Docker

### Create Executable

```bash
# Using Makefile
make package

# Manual creation
pip install pyinstaller
pyinstaller --onefile --name a2t-standalone audio_to_text.py

# Use the executable
./dist/a2t-standalone audio.mp3
```

### Distribute Executable

```bash
# Copy to system PATH
sudo cp dist/a2t-standalone /usr/local/bin/a2t
sudo chmod +x /usr/local/bin/a2t

# Now available system-wide
a2t audio.mp3
```

## 🌐 Method 4: System-wide Installation

**Best for**: Regular command-line usage

### Option A: Docker Wrapper

```bash
# Copy Docker wrapper to PATH
sudo cp a2t /usr/local/bin/
sudo chmod +x /usr/local/bin/a2t

# Use from anywhere
cd ~/Downloads
a2t audio.mp3
```

### Option B: Python Entry Points

```bash
# Install package globally
pip install .

# Available as system commands
audio-to-text ~/Music/podcast.mp3
a2t-cli ~/Downloads/meeting.wav --format srt
```

## 📋 Method 5: Makefile Commands

**Best for**: Development and automation

```bash
# Build Docker image
make build

# Run conversion
make run FILE=audio.mp3
make run FILE=audio.wav ARGS="--model large --format srt"

# Test installation
make test

# Create sample audio for testing
make sample
make run FILE=sample_audio.wav

# Install as Python package
make install

# Create standalone executable
make package

# Clean up
make clean
```

## 🔄 Method 6: CI/CD Integration

**Best for**: Automated processing, batch jobs

### GitHub Actions Example

```yaml
name: Audio Processing
on: [push]
jobs:
    process-audio:
        runs-on: ubuntu-latest
        steps:
            - uses: actions/checkout@v2
            - name: Process Audio Files
              run: |
                  docker build -t audio-to-text .
                  for file in *.mp3; do
                    docker run --rm -v $PWD:/audio audio-to-text "$file"
                  done
```

### Docker Compose for Batch Processing

```yaml
# docker-compose.batch.yml
version: '3.8'
services:
    batch-processor:
        build: .
        volumes:
            - ./input:/audio
            - ./output:/output
        command: |
            bash -c "
              for file in /audio/*.mp3; do
                echo Processing $$file
                python /app/audio_to_text.py $$file --model base
              done
            "
```

## 🎯 Deployment Scenarios

### Scenario 1: Personal Use

**Recommended**: Docker wrapper (`./a2t`)

-   No complex setup
-   Works on any system with Docker
-   Automatic dependency management

### Scenario 2: Development Team

**Recommended**: Python package + Docker

-   Use Python package for development
-   Use Docker for consistent deployment
-   Version control with Git

### Scenario 3: End Users (Non-technical)

**Recommended**: Standalone executable

-   Single file, no dependencies
-   GUI integration possible
-   Easy distribution

### Scenario 4: Server/Cloud Deployment

**Recommended**: Docker container

-   Scalable with orchestration
-   Consistent environment
-   Easy updates

### Scenario 5: Integration with Other Tools

**Recommended**: Python package

-   Import as module
-   Programmatic access
-   Custom workflows

## 📊 Performance Comparison

| Method         | Setup Time   | Runtime Speed   | Memory Usage | Portability       |
| -------------- | ------------ | --------------- | ------------ | ----------------- |
| Docker         | Medium       | Slightly slower | Higher       | Excellent         |
| Python Package | Fast         | Fastest         | Lowest       | Good              |
| Executable     | Slow (build) | Fast            | Medium       | Excellent         |
| System Install | Fast         | Fastest         | Lowest       | Platform-specific |

## 🛠️ Quick Setup for Different Environments

### macOS

```bash
# Install Docker Desktop
brew install --cask docker

# Clone and run
git clone <repo>
cd A2V
./a2t audio.mp3
```

### Linux (Ubuntu/Debian)

```bash
# Install Docker
sudo apt update
sudo apt install docker.io
sudo usermod -aG docker $USER

# Clone and run
git clone <repo>
cd A2V
./a2t audio.mp3
```

### Windows

```bash
# Install Docker Desktop for Windows
# Then in PowerShell or WSL:
git clone <repo>
cd A2V
./a2t audio.mp3
```

### Cloud (AWS/GCP/Azure)

```bash
# Use Docker-based deployment
docker pull audio-to-text:latest
docker run --rm -v /data:/audio audio-to-text:latest file.mp3
```

## 🔧 Troubleshooting Deployment

### Docker Issues

```bash
# Check Docker status
docker --version
docker info

# Rebuild image
./a2t --build

# View logs
docker logs <container_id>
```

### Python Package Issues

```bash
# Reinstall
pip uninstall audio-to-text-converter
pip install .

# Check entry points
pip show audio-to-text-converter
```

### Permission Issues

```bash
# Make scripts executable
chmod +x a2t entrypoint.sh

# Fix Docker permissions (Linux)
sudo usermod -aG docker $USER
```

### Path Issues

```bash
# Check if command is in PATH
which a2t
which audio-to-text

# Add to PATH temporarily
export PATH=$PATH:/path/to/A2V
```

## 🎉 Success!

After following any of these methods, you can now:

✅ Run audio-to-text conversion from anywhere  
✅ Process any supported audio format  
✅ Choose different AI models for accuracy vs speed  
✅ Generate text, SRT, or VTT output  
✅ Integrate with other tools and workflows

Choose the method that best fits your use case and environment!
