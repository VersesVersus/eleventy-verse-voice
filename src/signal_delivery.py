from __future__ import annotations

import subprocess
from pathlib import Path


def send_audio(
    *,
    signal_cli_path: str,
    account: str,
    recipients: list[str],
    message_text: str,
    audio_path: Path,
    dry_run: bool,
) -> None:
    if not recipients:
        raise ValueError("At least one recipient is required")

    for recipient in recipients:
        cmd = [
            signal_cli_path,
            "-a",
            account,
            "send",
            "--message",
            message_text,
            "--attachment",
            str(audio_path),
            recipient,
        ]

        if dry_run:
            print(f"[DRY_RUN] Would run: {' '.join(cmd)}")
            continue

        subprocess.run(cmd, check=True)
