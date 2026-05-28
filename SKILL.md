---
name: video-analyzer
description: Analyze video content, extract audio transcription, and generate summary outlines. Use when the user asks to analyze a video, summarize video content, extract key points from a video, create a video outline, or get a video transcript. Trigger whenever the user mentions video analysis, video summarization, video transcription, or needs to understand the content of a video file.
---

# Video Analyzer Skill

A skill for analyzing video files, extracting audio transcription, and generating comprehensive summary outlines.

## When to Use

- User asks to "analyze this video" or "summarize a video"
- User wants key points extracted from a video
- User needs a transcript of video audio
- User wants an outline of video content
- User asks "what's in this video?"

## Dependencies

- Python 3.7+
- OpenAI Whisper for audio transcription
- ffmpeg for audio extraction

## Workflow

### 1. Check Requirements

First verify the required tools are available:

```powershell
# Check if ffmpeg is installed
ffmpeg -version

# Check if Python is available
python --version
```

### 2. Extract Audio from Video

Use ffmpeg to extract audio track from the video file:

```powershell
ffmpeg -i "input_video.mp4" -vn -acodec libmp3lame -q:a 2 "output_audio.mp3"
```

### 3. Transcribe Audio

Use the provided transcription script to convert audio to text:

```powershell
python scripts/transcribe.py --audio "output_audio.mp3" --output "transcript.txt"
```

### 4. Generate Summary Outline

Use the analysis script to create a structured summary:

```powershell
python scripts/analyze.py --transcript "transcript.txt" --output "summary.md"
```

## Scripts

### scripts/transcribe.py

Uses OpenAI Whisper to transcribe audio files. Supports multiple models:
- `tiny` - Fastest, least accurate
- `base` - Good balance
- `small` - Better accuracy
- `medium` - High accuracy
- `large` - Best accuracy, slowest

### scripts/analyze.py

Processes transcript to generate:
- Executive summary (1 paragraph)
- Key points (bullet points)
- Chapter breakdown with timestamps
- Main topics discussed
- Action items (if applicable)

## Output Format

The summary output includes:

1. **Video Title** - Auto-generated or user-provided
2. **Duration** - Total video length
3. **Executive Summary** - Brief overview
4. **Key Points** - Main takeaways
5. **Chapter Outline** - Timed sections
6. **Topics Covered** - List of subjects
7. **Transcript Snippet** - Sample of full text

## Tips

- For long videos (>30 min), use `large` model for better accuracy
- For quick analysis, use `base` model
- Support formats: MP4, AVI, MKV, MOV, WMV
