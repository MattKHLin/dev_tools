from common import iter_repo_dirs, run, echo


def main():
    for folder in iter_repo_dirs("."):
        # check .git dir
        r = run(["git", "rev-parse", "--is-inside-work-tree"], cwd=folder)
        if r.returncode == 0:
            echo(f"===== {folder} =====")
            r2 = run(["git", "show", "--pretty="""], cwd=folder)
            if r2.stdout:
                echo(r2.stdout.rstrip())
            echo("\n")


if __name__ == "__main__":
    main()
