import argparse
import re
from collections import Counter

def read_transcript(transcript_path):
    """Read transcript file"""
    with open(transcript_path, 'r', encoding='utf-8') as f:
        content = f.read()
    return content

def extract_segments(content):
    """Extract timestamped segments"""
    segments = []
    pattern = r'\[(\d+\.\d+)s - (\d+\.\d+)s\] (.+)'
    
    for line in content.split('\n'):
        match = re.match(pattern, line)
        if match:
            start = float(match.group(1))
            end = float(match.group(2))
            text = match.group(3).strip()
            segments.append({'start': start, 'end': end, 'text': text})
    
    return segments

def format_time(seconds):
    """Format seconds to MM:SS"""
    mins = int(seconds // 60)
    secs = int(seconds % 60)
    return f"{mins:02d}:{secs:02d}"

def generate_summary(segments, full_text):
    """Generate analysis and summary from transcript"""
    if not segments:
        return "No segments found for analysis"
    
    # Calculate duration
    total_duration = segments[-1]['end'] if segments else 0
    
    # Extract key phrases (simple approach)
    all_text = ' '.join([s['text'] for s in segments])
    words = re.findall(r'\b[a-zA-Z]{4,}\b', all_text.lower())
    common_words = Counter(words).most_common(10)
    
    # Generate chapters (every 5 minutes)
    chapters = []
    chapter_interval = 300  # 5 minutes in seconds
    
    current_chapter = 0
    chapter_text = []
    
    for seg in segments:
        chapter_num = int(seg['start'] // chapter_interval)
        
        if chapter_num > current_chapter:
            if chapter_text:
                chapters.append({
                    'start': current_chapter * chapter_interval,
                    'end': chapter_num * chapter_interval,
                    'content': ' '.join(chapter_text[:3])
                })
            current_chapter = chapter_num
            chapter_text = []
        
        chapter_text.append(seg['text'])
    
    # Add last chapter
    if chapter_text:
        chapters.append({
            'start': current_chapter * chapter_interval,
            'end': total_duration,
            'content': ' '.join(chapter_text[:3])
        })
    
    # Build output
    output = []
    output.append("# Video Analysis Summary\n")
    output.append("## Overview\n")
    output.append(f"- **Total Duration**: {format_time(total_duration)}")
    output.append(f"- **Total Segments**: {len(segments)}")
    output.append("")
    
    output.append("## Executive Summary\n")
    output.append("This video covers the following main topics (based on transcript analysis):")
    output.append("")
    output.append("- " + (segments[0]['text'][:200] + '...' if len(segments) > 0 else 'N/A'))
    output.append("")
    
    output.append("## Key Topics\n")
    output.append("Frequently mentioned terms:")
    output.append("")
    for word, count in common_words:
        output.append(f"- {word}: mentioned {count} times")
    output.append("")
    
    output.append("## Chapter Outline\n")
    for i, chapter in enumerate(chapters, 1):
        output.append(f"### Chapter {i}: {format_time(chapter['start'])} - {format_time(chapter['end'])}")
        output.append(f"\n{chapter['content'][:300]}...\n")
    
    output.append("## Key Points\n")
    output.append("Important moments from the transcript:")
    output.append("")
    
    # Pick some representative segments
    step = max(1, len(segments) // 5)
    for i in range(0, len(segments), step):
        seg = segments[i]
        output.append(f"- [{format_time(seg['start'])}] {seg['text'][:100]}...")
    
    return '\n'.join(output)

def main():
    parser = argparse.ArgumentParser(description="Analyze transcript and generate summary")
    parser.add_argument("--transcript", required=True, help="Input transcript file")
    parser.add_argument("--output", required=True, help="Output summary file")
    
    args = parser.parse_args()
    
    print(f"Reading transcript: {args.transcript}")
    content = read_transcript(args.transcript)
    segments = extract_segments(content)
    
    print(f"Analyzing {len(segments)} segments...")
    summary = generate_summary(segments, content)
    
    with open(args.output, 'w', encoding='utf-8') as f:
        f.write(summary)
    
    print(f"Summary saved to: {args.output}")
    print("\n" + "="*50)
    print(summary)

if __name__ == "__main__":
    main()
