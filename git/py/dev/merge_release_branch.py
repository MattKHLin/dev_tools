import argparse
from common import iter_repo_dirs, run, echo


def main():
    p = argparse.ArgumentParser(description="Create dev branch and merge origin/release/<folder> into it")
    p.add_argument("dev_branch", help="dev branch name to create")
    args = p.parse_args()

    for folder in iter_repo_dirs("."):
        echo(f"=== {folder} ===")
        run(["git", "fetch", "origin", f"release/{folder}"], cwd=folder)
        run(["git", "checkout", "-B", args.dev_branch, f"origin/{folder}"], cwd=folder)
        run(["git", "lfs", "pull"], cwd=folder)
        run(["git", "lfs", "checkout"], cwd=folder)
        run(["git", "reset", "HEAD"], cwd=folder)
        run(["git", "checkout", "."], cwd=folder)
        run(["git", "merge", "--no-edit", f"origin/release/{folder}"], cwd=folder)


if __name__ == "__main__":
    main()
