# Video Analyzer Skill

A Codex skill for analyzing video content, extracting audio transcription, and generating comprehensive summary outlines.

## Features

- Extract audio from video files (MP4, AVI, MKV, MOV, WMV)
- Transcribe audio using OpenAI Whisper
- Generate structured summaries with timestamps
- Create chapter outlines and key points

## Installation

```bash
pip install openai-whisper
```

Also requires ffmpeg installed on your system.

## Usage

### 1. Transcribe a video

```bash
python scripts/transcribe.py --input "video.mp4" --output "transcript.txt" --model base
```

### 2. Generate analysis summary

```bash
python scripts/analyze.py --transcript "transcript.txt" --output "summary.md"
```

## Model Options

- `tiny` - Fastest, least accurate
- `base` - Good balance (default)
- `small` - Better accuracy
- `medium` - High accuracy
- `large` - Best accuracy, slowest

## Output Format

The analysis generates:
- Executive summary
- Key topics with frequency counts
- Timed chapter outlines
- Important moment highlights
