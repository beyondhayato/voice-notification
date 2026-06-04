"""
Claude Code voice notification hook.
Plays a WAV file when invoked — used as a PostToolUse or Stop hook.

Usage:
  python notify.py complete     # plays voices/complete.wav
  python notify.py review       # plays voices/review.wav
  python notify.py briefing     # plays voices/briefing.wav

Place your own WAV files in the voices/ folder.
"""
import sys
import subprocess
from pathlib import Path

VOICES_DIR = Path(__file__).parent / "voices"

ALIASES = {
    "complete":  "complete.wav",
    "review":    "review.wav",
    "briefing":  "briefing.wav",
    "approval":  "approval.wav",
}

def play(wav_path: Path):
    if not wav_path.exists():
        return
    # Windows: use PowerShell's SoundPlayer (no external deps)
    subprocess.Popen(
        ["powershell", "-c",
         f"(New-Object Media.SoundPlayer '{wav_path}').PlaySync()"],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )

if __name__ == "__main__":
    key = sys.argv[1] if len(sys.argv) > 1 else "complete"
    filename = ALIASES.get(key, key if key.endswith(".wav") else key + ".wav")
    play(VOICES_DIR / filename)
