from common import iter_repo_dirs, run, echo


def main():
    for folder in iter_repo_dirs("."):
        r = run(["git", "rev-parse", "--is-inside-work-tree"], cwd=folder)
        if r.returncode == 0:
            r2 = run(["git", "rev-parse", "--abbrev-ref", "HEAD"], cwd=folder)
            local_branch = r2.stdout.strip()
            echo(f"=== {folder} ===")
            echo(f"Local branch: {local_branch}")
            r3 = run(["git", "ls-remote", "--heads", "origin"], cwd=folder)
            heads = []
            if r3.returncode == 0:
                for line in r3.stdout.splitlines():
                    parts = line.split()
                    if len(parts) >= 2 and parts[1].startswith("refs/heads/"):
                        heads.append(parts[1].replace("refs/heads/", ""))
            echo("Remote branches:")
            for h in heads:
                echo(h)
            echo("")
        else:
            echo(f"=== {folder} ===")
            echo("Not a git repo\n")


if __name__ == "__main__":
    main()
