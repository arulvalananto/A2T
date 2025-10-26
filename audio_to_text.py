#!/usr/bin/env python3
"""
Audio to Text Converter using OpenAI Whisper
A simple CLI tool that converts audio files to text and saves the transcription
in the same directory as the source file.
"""

import os
import sys
import click
import whisper
from pathlib import Path
from tqdm import tqdm


def validate_audio_file(audio_path):
    """Validate if the audio file exists and has supported format."""
    if not os.path.exists(audio_path):
        raise click.FileError(f"Audio file not found: {audio_path}")

    # Supported audio formats by Whisper
    supported_formats = {
        ".mp3",
        ".wav",
        ".m4a",
        ".flac",
        ".ogg",
        ".mp4",
        ".avi",
        ".mov",
        ".mkv",
    }
    file_ext = Path(audio_path).suffix.lower()

    if file_ext not in supported_formats:
        raise click.BadParameter(
            f"Unsupported audio format: {file_ext}. "
            f"Supported formats: {', '.join(supported_formats)}"
        )

    return True


def get_output_path(audio_path, output_format):
    """Generate output file path in the same directory as the audio file."""
    audio_file = Path(audio_path)
    output_file = audio_file.parent / f"{audio_file.stem}.{output_format}"
    return str(output_file)


@click.command()
@click.argument("audio_file", type=click.Path(exists=True))
@click.option(
    "--model",
    default="base",
    type=click.Choice(["tiny", "base", "small", "medium", "large"]),
    help="Whisper model size (default: base)",
)
@click.option(
    "--language",
    default=None,
    help="Language code (e.g., en, es, fr). Auto-detect if not specified.",
)
@click.option(
    "--format",
    "output_format",
    default="txt",
    type=click.Choice(["txt", "srt", "vtt"]),
    help="Output format (default: txt)",
)
@click.option("--verbose", is_flag=True, help="Show detailed progress information")
def transcribe_audio(audio_file, model, language, output_format, verbose):
    """
    Convert audio file to text using OpenAI Whisper.

    AUDIO_FILE: Path to the audio file to transcribe
    """
    try:
        # Validate input file
        validate_audio_file(audio_file)

        # Get output file path
        output_path = get_output_path(audio_file, output_format)

        click.echo(f"🎵 Processing audio file: {audio_file}")
        click.echo(f"📝 Output will be saved to: {output_path}")
        click.echo(f"🤖 Using Whisper model: {model}")

        if language:
            click.echo(f"🌍 Language: {language}")
        else:
            click.echo("🌍 Language: Auto-detect")

        # Load Whisper model
        click.echo("\n⏳ Loading Whisper model...")
        with tqdm(desc="Loading model", disable=not verbose) as pbar:
            model_obj = whisper.load_model(model)
            pbar.update(1)

        # Transcribe audio
        click.echo("🔄 Transcribing audio...")

        transcribe_options = {
            "verbose": verbose,
            "fp16": False,  # For better compatibility
        }

        if language:
            transcribe_options["language"] = language

        result = model_obj.transcribe(audio_file, **transcribe_options)

        # Save transcription based on format
        click.echo(f"💾 Saving transcription to {output_format.upper()} format...")

        if output_format == "txt":
            # Plain text format
            with open(output_path, "w", encoding="utf-8") as f:
                f.write(result["text"].strip())

        elif output_format == "srt":
            # SRT subtitle format
            with open(output_path, "w", encoding="utf-8") as f:
                for i, segment in enumerate(result["segments"], 1):
                    start_time = format_timestamp(segment["start"])
                    end_time = format_timestamp(segment["end"])
                    text = segment["text"].strip()

                    f.write(f"{i}\n")
                    f.write(f"{start_time} --> {end_time}\n")
                    f.write(f"{text}\n\n")

        elif output_format == "vtt":
            # WebVTT format
            with open(output_path, "w", encoding="utf-8") as f:
                f.write("WEBVTT\n\n")
                for segment in result["segments"]:
                    start_time = format_timestamp_vtt(segment["start"])
                    end_time = format_timestamp_vtt(segment["end"])
                    text = segment["text"].strip()

                    f.write(f"{start_time} --> {end_time}\n")
                    f.write(f"{text}\n\n")

        # Display results
        click.echo("\n✅ Transcription completed successfully!")
        click.echo(f"📄 Output saved to: {output_path}")

        if verbose:
            click.echo(f"\n📊 Transcription Stats:")
            click.echo(f"   - Duration: {result.get('duration', 'Unknown')} seconds")
            click.echo(f"   - Language detected: {result.get('language', 'Unknown')}")
            click.echo(f"   - Text length: {len(result['text'])} characters")

        # Show preview of transcription
        preview_text = result["text"].strip()
        if len(preview_text) > 200:
            preview_text = preview_text[:200] + "..."

        click.echo(f"\n📖 Preview:")
        click.echo(f"   {preview_text}")

    except Exception as e:
        click.echo(f"❌ Error: {str(e)}", err=True)
        sys.exit(1)


def format_timestamp(seconds):
    """Format seconds to SRT timestamp format (HH:MM:SS,mmm)."""
    hours = int(seconds // 3600)
    minutes = int((seconds % 3600) // 60)
    secs = int(seconds % 60)
    milliseconds = int((seconds % 1) * 1000)
    return f"{hours:02d}:{minutes:02d}:{secs:02d},{milliseconds:03d}"


def format_timestamp_vtt(seconds):
    """Format seconds to WebVTT timestamp format (HH:MM:SS.mmm)."""
    hours = int(seconds // 3600)
    minutes = int((seconds % 3600) // 60)
    secs = int(seconds % 60)
    milliseconds = int((seconds % 1) * 1000)
    return f"{hours:02d}:{minutes:02d}:{secs:02d}.{milliseconds:03d}"


if __name__ == "__main__":
    transcribe_audio()
