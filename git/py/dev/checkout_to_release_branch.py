from common import iter_repo_dirs, run, echo


def main():
    for folder in iter_repo_dirs("."):
        name = folder.rstrip("/")
        echo(f"=== {name} ===")
        branch = f"origin/release/{name}"
        echo(branch)
        run(["git", "checkout", branch], cwd=folder)
        run(["git", "pull"], cwd=folder)
        r = run(["git", "branch"], cwd=folder)
        if r.stdout:
            echo(r.stdout.rstrip())


if __name__ == "__main__":
    main()
