from __future__ import annotations

import shlex
import shutil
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
    # Kept for backward compatibility in config; delivery now goes through
    # OpenClaw's message path to avoid signal-cli lock conflicts.
    _ = signal_cli_path

    if not recipients:
        raise ValueError("At least one recipient is required")

    main_workspace = (Path.home() / ".openclaw" / "workspace").resolve()
    source_audio = audio_path.resolve()

    staged_audio = source_audio
    staged_copy = False
    try:
        source_audio.relative_to(main_workspace)
        in_allowed_workspace = True
    except ValueError:
        in_allowed_workspace = False

    if not in_allowed_workspace:
        staging_dir = main_workspace / ".outgoing"
        staging_dir.mkdir(parents=True, exist_ok=True)
        staged_audio = staging_dir / source_audio.name
        shutil.copy2(source_audio, staged_audio)
        staged_copy = True

    try:
        for recipient in recipients:
            cmd = [
                "openclaw",
                "message",
                "send",
                "--channel",
                "signal",
                "--target",
                recipient,
                "--message",
                message_text,
                "--media",
                str(staged_audio),
            ]

            # `openclaw message send --account` expects an account id (e.g. "default"),
            # not an E.164 number. Most single-account setups should omit this.
            if account and not account.startswith("+"):
                cmd.extend(["--account", account])

            if dry_run:
                cmd.append("--dry-run")
                print(f"[DRY_RUN] Would run: {shlex.join(cmd)}")
                subprocess.run(cmd, check=True)
                continue

            subprocess.run(cmd, check=True)
    finally:
        if staged_copy and staged_audio.exists():
            staged_audio.unlink(missing_ok=True)
