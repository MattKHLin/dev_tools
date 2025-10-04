from common import iter_repo_dirs, run, echo


def main():
    for folder in iter_repo_dirs("."):
        run(["git", "fetch", "origin", folder, "--quiet"], cwd=folder)
        r = run(["git", "rev-parse", "--is-inside-work-tree"], cwd=folder)
        if r.returncode != 0:
            echo(f"=== {folder} ===\nNot a git repo")
            continue

        r2 = run(["git", "rev-parse", "--abbrev-ref", "HEAD"], cwd=folder)
        local_branch = r2.stdout.strip()
        remote_branch = folder

        local_commit = run(["git", "rev-parse", local_branch], cwd=folder).stdout.strip()
        rhead = run(["git", "ls-remote", "origin", remote_branch], cwd=folder)
        remote_commit = ""
        if rhead.returncode == 0:
            for line in rhead.stdout.splitlines():
                if line.strip().endswith(f"refs/heads/{remote_branch}"):
                    remote_commit = line.split()[0]
                    break

        echo(f"=== {folder} ===")
        echo(f"Local branch: {local_branch} ({local_commit})")
        echo(f"Remote branch: {remote_branch} ({remote_commit})")
        if local_commit and remote_commit and local_commit == remote_commit:
            echo("✅ 同步")
        else:
            echo("⚠️ 不同步")
            r3 = run(["git", "log", "HEAD..origin/" + folder, "--oneline"], cwd=folder)
            if r3.stdout:
                echo(r3.stdout.rstrip())


if __name__ == "__main__":
    main()
