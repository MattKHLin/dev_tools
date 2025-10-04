import argparse
from common import iter_repo_dirs, run, echo


def main():
    p = argparse.ArgumentParser(description="Checkout target branch in each repo")
    p.add_argument("branch", help="branch name to checkout")
    args = p.parse_args()

    for folder in iter_repo_dirs("."):
        echo(f"=== {folder} ===")
        run(["git", "checkout", args.branch], cwd=folder)
        r = run(["git", "branch"], cwd=folder)
        if r.stdout:
            echo(r.stdout.rstrip())


if __name__ == "__main__":
    main()
