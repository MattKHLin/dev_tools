import argparse
from common import iter_repo_dirs, run, echo


def main():
    p = argparse.ArgumentParser(description="Create dev branches from origin/<folder>")
    p.add_argument("branch", help="dev branch name to create")
    args = p.parse_args()

    for folder in iter_repo_dirs("."):
        echo(f"=== {folder} ===")
        run(["git", "fetch", "origin", folder], cwd=folder)
        r = run(["git", "checkout", "-B", args.branch, f"origin/{folder}",], cwd=folder)
        if r.returncode != 0:
            echo(r.stderr.strip())


if __name__ == "__main__":
    main()
