import os
import re
import functools
import subprocess
from typing import Tuple


def is_under_tmux() -> bool:
    """
    Return `True` if running under tmux.
    """

    return os.getenv("TMUX", "").strip() != ""


def get_parent_pid(pid: int) -> int:
    """
    Return the parent process ID of the given process ID.
    """
    with open(f"/proc/{pid}/stat") as f:
        data = f.read().split()
        return int(data[3])


@functools.lru_cache(maxsize=1)
def get_nvim_version() -> Tuple[int, int, int]:
    """
    Return (major, minor, patch) of the Neovim installed on the system.
    This runs `nvim --version` once and caches the result.
    """
    try:
        output = subprocess.check_output(["nvim", "--version"], text=True)
    except (FileNotFoundError, subprocess.CalledProcessError):
        return (0, 0, 0)

    match = re.search(r"NVIM v?(\d+)\.(\d+)\.(\d+)", output)
    if not match:
        return (0, 0, 0)
    return tuple(map(int, match.groups()))  # type: ignore
