from common import iter_repo_dirs, run, echo


def main():
    for folder in iter_repo_dirs("."):
        r = run(["git", "rev-parse", "--is-inside-work-tree"], cwd=folder)
        if r.returncode == 0:
            echo(folder)
            r2 = run(["git", "log", "-1", "--oneline"], cwd=folder)
            if r2.stdout:
                echo(r2.stdout.rstrip())


if __name__ == "__main__":
    main()
