"""Claude Code Notification Hook - macOS Desktop Alerts

Sends system notifications when Claude needs attention:
- Permission prompts (Claude needs approval)
- Idle prompts (waiting for user input)

Uses: osascript, afplay, say
"""
# ruff: noqa: INP001, BLE001, S603

import json
import subprocess
import sys
from argparse import ArgumentParser
from contextlib import suppress

# ===== 設定區 =====
SOUND_FILE = "/System/Library/Sounds/Purr.aiff"  # 音效檔案
VOICE_TEXT = "欸欸～Claudeちゃん在呼喚你喵～ (=^･ω･^=)"  # TTS 文字

PERMISSION_PROMPT_TEXT = "拜託～給Claudeちゃん權限繼續喵 (´;ω;`)"
IDLE_PROMPT_TEXT = "你跑去哪了？Claudeちゃん在等你喵～ (´・ω・`)"


def _run(*args: str) -> None:
    """執行指令，忽略所有錯誤。"""
    with suppress(OSError):
        subprocess.run(args, check=False, capture_output=True)


def send_notification(
    title: str,
    message: str,
    *,
    sound: bool = False,
    voice: bool = False,
) -> None:
    """Send a notification with optional sound and voice."""
    _run(
        "/usr/bin/osascript",
        "-e",
        f'display notification "{message}" with title "{title}"',
    )
    if sound:
        _run("/usr/bin/afplay", SOUND_FILE)
    if voice:
        _run("say", VOICE_TEXT)


def main() -> None:
    """Main function."""
    parser = ArgumentParser()
    parser.add_argument("--sound", action="store_true", help="Play notification sound")
    parser.add_argument("--voice", action="store_true", help="Play TTS voice")
    args = parser.parse_args()

    try:
        data = json.loads(sys.stdin.read())
    except Exception:
        sys.exit(0)

    notification_type = data.get("notification_type")
    # message = data.get("message", "")

    if notification_type == "permission_prompt":
        send_notification(
            "Claude - Permission Required",
            PERMISSION_PROMPT_TEXT,
            sound=args.sound,
            voice=args.voice,
        )
    elif notification_type == "idle_prompt":
        send_notification(
            "Claude - Waiting",
            IDLE_PROMPT_TEXT,
            sound=args.sound,
            voice=args.voice,
        )


if __name__ == "__main__":
    main()
