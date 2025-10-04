import argparse
from common import iter_repo_dirs, run, echo


def main():
    parser = argparse.ArgumentParser(description="Cherry-pick the latest commit from a source branch into each repo")
    parser.add_argument("branch", help="source branch to cherry-pick from")
    args = parser.parse_args()

    for folder in iter_repo_dirs("."):
        echo(f"=== {folder} ===")
        # Verify git repo
        r = run(["git", "rev-parse", "--is-inside-work-tree"], cwd=folder)
        if r.returncode != 0:
            echo("Not a git repo")
            continue

        # Fetch the branch
        run(["git", "fetch", "origin", folder], cwd=folder)

        # Get latest commit on source branch
        r = run(["git", "rev-list", "-n", "1", args.branch], cwd=folder)
        source_commit = r.stdout.strip() if r.returncode == 0 else ""
        if not source_commit:
            echo(f"❌ 沒有找到 {args.branch} 的 commit")
            continue

        # Cherry-pick
        r = run(["git", "cherry-pick", source_commit], cwd=folder)
        if r.returncode != 0:
            echo(r.stderr.strip())


if __name__ == "__main__":
    main()
