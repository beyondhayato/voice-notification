# voice-notification

[English](README.md)

Claude Code が作業を完了したとき、自分の声で通知が鳴る Claude Code フック。

システムの無機質な通知音ではなく、自分自身の声で *「作業が完了しました」* と聞こえる。

---

## なぜ作ったか

Claude Code が長いタスクを自律実行しているとき、画面から目を離す。バックグラウンドのウィンドウに出る視覚的な通知では気づけない。

音声通知は有効だが、既製の TTS 音声はロボット的で聞き流しやすい。

自分の声を録音して再生するのは：
- 即座に認識できる（自分の声）
- 無視しにくい（脳が自己関連の音として処理する）
- ランニングコストゼロ

---

## 仕組み

```
Claude Code がタスクを完了
    └─ Stop フックが発火
          └─ python notify.py complete
                └─ voices/complete.wav を PowerShell SoundPlayer で再生
```

フックは `.claude/settings.json` に設定する：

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

## セットアップ

### 1. 声を録音する

通知フレーズを自分で録音し、WAV ファイルとして `voices/` に保存する：

```
voices/
  complete.wav    # 「作業が完了しました」
  review.wav      # 「確認をお願いします」
  briefing.wav    # 「ブリーフィング完了です」
  approval.wav    # 「承認をお待ちしています」
```

WAV ファイルは生体情報にあたるため、このリポジトリには含めていない（`.gitignore` 除外済み）。

### 2. 声をクローンする（オプション）

生録音ではなく AI 生成版の自分の声を使いたい場合は、数分分の音声を学習データとして [Style-Bert-VITS2](https://github.com/litagin02/Style-Bert-VITS2) または [Fish Speech](https://github.com/fishaudio/fish-speech) でモデルを作成する。

### 3. フックを登録する

`.claude/settings.json`（ユーザーレベルまたはプロジェクトレベル）に追記：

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

## 使い方

```bash
python notify.py complete    # voices/complete.wav を再生
python notify.py review      # voices/review.wav を再生
python notify.py briefing    # voices/briefing.wav を再生
```

Python 標準ライブラリのみで動作。音声再生は PowerShell の `Media.SoundPlayer`（Windows 標準）を使用。

---

## ライセンス

MIT
