import argparse
import os
import sys

def check_dependencies():
    """Check if required packages are installed"""
    try:
        import whisper
        return True
    except ImportError:
        print("OpenAI Whisper not found. Installing...")
        os.system("pip install openai-whisper")
        return True

def transcribe_audio(audio_path, output_path, model_size="base"):
    """Transcribe audio file using Whisper"""
    import whisper
    
    print(f"Loading Whisper model: {model_size}")
    model = whisper.load_model(model_size)
    
    print(f"Transcribing: {audio_path}")
    result = model.transcribe(audio_path, verbose=True)
    
    # Write full transcript
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write("# Full Transcript\n\n")
        f.write(result["text"])
        f.write("\n\n---\n\n# Segments with Timestamps\n\n")
        
        for segment in result["segments"]:
            start = segment["start"]
            end = segment["end"]
            text = segment["text"]
            f.write(f"[{start:.1f}s - {end:.1f}s] {text}\n")
    
    print(f"Transcript saved to: {output_path}")
    return result

def extract_audio(video_path, output_audio_path):
    """Extract audio from video using ffmpeg"""
    import subprocess
    
    cmd = [
        "ffmpeg",
        "-i", video_path,
        "-vn",
        "-acodec", "libmp3lame",
        "-q:a", "2",
        "-y",
        output_audio_path
    ]
    
    print(f"Extracting audio from: {video_path}")
    subprocess.run(cmd, capture_output=True)
    print(f"Audio extracted to: {output_audio_path}")

def main():
    parser = argparse.ArgumentParser(description="Transcribe video/audio files")
    parser.add_argument("--input", required=True, help="Input video or audio file")
    parser.add_argument("--output", required=True, help="Output transcript file")
    parser.add_argument("--model", default="base", help="Whisper model size (tiny/base/small/medium/large)")
    
    args = parser.parse_args()
    
    check_dependencies()
    
    input_path = args.input
    
    # If input is video, extract audio first
    audio_extensions = ['.mp3', '.wav', '.m4a', '.flac']
    video_extensions = ['.mp4', '.avi', '.mkv', '.mov', '.wmv']
    
    file_ext = os.path.splitext(input_path)[1].lower()
    
    if file_ext in video_extensions:
        audio_path = os.path.splitext(input_path)[0] + "_audio.mp3"
        extract_audio(input_path, audio_path)
    else:
        audio_path = input_path
    
    # Transcribe
    transcribe_audio(audio_path, args.output, args.model)

if __name__ == "__main__":
    main()
