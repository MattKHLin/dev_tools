import os
import subprocess
from typing import Iterable


def iter_repo_dirs(base_dir: str = ".") -> Iterable[str]:
    for name in os.listdir(base_dir):
        path = os.path.join(base_dir, name)
        if os.path.isdir(path):
            yield name


def run(cmd: list[str], cwd: str | None = None) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, cwd=cwd, text=True, capture_output=True, shell=False)


def echo(msg: str) -> None:
    print(msg, flush=True)
