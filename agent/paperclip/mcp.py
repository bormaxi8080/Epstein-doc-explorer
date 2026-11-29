#!/usr/bin/env python3
"""Start this project's Codebase MCP with private, reboot-safe runtime paths."""

import os
import shutil
from pathlib import Path


def main():
    root = Path(__file__).resolve().parents[2]
    profile = Path(os.environ["EPSTEIN_PAPERCLIP_PROFILE"]).resolve(strict=True)
    if profile == root or root in profile.parents:
        raise SystemExit("Paperclip profile must be outside the checkout")
    runtime = Path("/private/tmp") / f"epstein-paperclip-cbm-{os.getuid()}"
    os.umask(0o077)
    for directory in (profile / "home", runtime):
        directory.mkdir(mode=0o700, parents=True, exist_ok=True)
        if directory.is_symlink() or directory.stat().st_uid != os.getuid():
            raise SystemExit("Unexpected MCP directory ownership")
        directory.chmod(0o700)
    binary = shutil.which("codebase-memory-mcp")
    if not binary:
        raise SystemExit("Codebase Memory MCP executable unavailable")
    env = {
        "HOME": str(profile / "home"),
        "PATH": os.environ.get("PATH", "/usr/bin:/bin"),
        "LANG": "en_US.UTF-8",
        "CBM_ALLOWED_ROOT": str(root),
        "CBM_RUNTIME_DIR": str(runtime),
    }
    os.chdir(root)
    os.execve(binary, [binary], env)


if __name__ == "__main__":
    main()
