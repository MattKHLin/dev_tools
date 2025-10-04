from common import iter_repo_dirs, echo
import os


def main():
    for folder in iter_repo_dirs("."):
        echo(folder)
        path = os.path.join(folder, "flashfs_base", "common", "etc", "conf.d", "config_version")
        try:
            with open(path, "r", encoding="utf-8", errors="ignore") as f:
                echo(f.read().rstrip())
        except FileNotFoundError:
            echo("(file not found)")


if __name__ == "__main__":
    main()
