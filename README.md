# voice-notification

A Claude Code hook that plays your own voice when the AI finishes work.

Instead of a generic system beep, you hear yourself say *"Task complete"* or *"Please review"* — in your own cloned voice.

---

## Why

When Claude Code runs long tasks autonomously, you look away. A visual notification on a background window isn't enough.

An audio cue works, but stock TTS sounds robotic and easy to ignore.

Recording yourself and playing it back is:
- Instantly recognizable (your own voice)
- Hard to ignore (your brain flags it as self-relevant)
- Zero ongoing cost

---

## How it works

```
Claude Code finishes a task
    └─ Stop hook fires
          └─ python notify.py complete
                └─ plays voices/complete.wav via PowerShell SoundPlayer
```

Hooks are configured in `.claude/settings.json`:

```json
{
  "hooks": {
    "Stop": [
      {
        "matcher": "",
        "hooks": [
          {
            "type": "command",
            "command": "python C:/path/to/voice-notification/notify.py complete"
          }
        ]
      }
    ]
  }
}
```

---

## Setup

### 1. Record your voice

Record yourself saying your notification phrases. Save as WAV files in `voices/`:

```
voices/
  complete.wav    # "Task complete"
  review.wav      # "Please review"
  briefing.wav    # "Briefing done"
  approval.wav    # "Waiting for approval"
```

The WAV files are excluded from this repo (`.gitignore`) — they contain your voice, which is biometric data.

### 2. Clone your voice with TTS (optional)

If you want AI-generated versions of your voice rather than raw recordings, train a model using [Style-Bert-VITS2](https://github.com/litagin02/Style-Bert-VITS2) or [Fish Speech](https://github.com/fishaudio/fish-speech) on a few minutes of your own audio.

The key phrases used in production:
- 「作業が完了しました」 (Task complete)
- 「確認をお願いします」 (Please review)
- 「ブリーフィング完了です」 (Briefing done)
- 「承認をお待ちしています」 (Waiting for approval)

### 3. Register the hook

Add to `.claude/settings.json` (user-level or project-level):

```json
{
  "hooks": {
    "Stop": [
      {
        "matcher": "",
        "hooks": [
          {
            "type": "command",
            "command": "python C:/path/to/voice-notification/notify.py complete"
          }
        ]
      }
    ]
  }
}
```

---

## Usage

```bash
python notify.py complete    # plays voices/complete.wav
python notify.py review      # plays voices/review.wav
python notify.py briefing    # plays voices/briefing.wav
```

No dependencies beyond Python's standard library. Audio playback uses PowerShell's `Media.SoundPlayer` (Windows built-in).

---

## License

MIT
