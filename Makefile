# Audio-to-Text Converter Makefile

.PHONY: help build run clean install test docker-build docker-run package

# Default target
help:
	@echo "🎵 Audio-to-Text Converter"
	@echo ""
	@echo "Available commands:"
	@echo "  make build         - Build Docker image"
	@echo "  make run FILE=x    - Run conversion on audio file"
	@echo "  make test          - Test installation"
	@echo "  make install       - Install as Python package"
	@echo "  make package       - Create standalone executable"
	@echo "  make clean         - Clean up generated files"
	@echo "  make shell         - Open shell in Docker container"
	@echo ""
	@echo "Examples:"
	@echo "  make run FILE=audio.mp3"
	@echo "  make run FILE=audio.wav ARGS='--model large --format srt'"

# Docker commands
build:
	@echo "🔨 Building Docker image..."
	docker build -t audio-to-text:latest .
	@echo "✅ Docker image built successfully!"

run:
	@if [ -z "$(FILE)" ]; then \
		echo "❌ Please specify FILE=<audio_file>"; \
		echo "Example: make run FILE=audio.mp3"; \
		exit 1; \
	fi
	@echo "🎵 Processing $(FILE)..."
	./a2t "$(FILE)" $(ARGS)

shell:
	@echo "🐚 Opening Docker container shell..."
	./a2t --shell

# Python package commands
install:
	@echo "📦 Installing as Python package..."
	pip install -e .
	@echo "✅ Package installed! Use: audio-to-text <file>"

test:
	@echo "🧪 Testing installation..."
	python test_installation.py

# Create standalone executable
package:
	@echo "📦 Creating standalone executable..."
	pip install pyinstaller
	pyinstaller --onefile --name a2t-standalone audio_to_text.py
	@echo "✅ Executable created in dist/a2t-standalone"

# Cleanup
clean:
	@echo "🧹 Cleaning up..."
	rm -rf __pycache__/
	rm -rf *.pyc
	rm -rf build/
	rm -rf dist/
	rm -rf *.egg-info/
	rm -f *.txt *.srt *.vtt
	rm -f sample_audio.wav
	docker image prune -f
	@echo "✅ Cleanup complete!"

# Development commands
dev-setup:
	@echo "🔧 Setting up development environment..."
	python3 -m venv venv
	source venv/bin/activate && pip install -r requirements.txt
	@echo "✅ Development environment ready!"
	@echo "Activate with: source venv/bin/activate"

lint:
	@echo "🔍 Linting code..."
	pip install black flake8
	black *.py
	flake8 *.py --max-line-length=88
	@echo "✅ Code linting complete!"

# Docker-compose commands
compose-up:
	@if [ -z "$(FILE)" ]; then \
		echo "❌ Please specify FILE=<audio_file>"; \
		exit 1; \
	fi
	docker-compose run --rm audio-to-text "$(FILE)" $(ARGS)

# Create sample audio for testing
sample:
	@echo "🎵 Creating sample audio file..."
	python create_test_audio.py
	@echo "✅ Sample audio created: sample_audio.wav"
	@echo "Test with: make run FILE=sample_audio.wav"