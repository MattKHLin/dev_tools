from common import iter_repo_dirs, run, echo


def main():
    for folder in iter_repo_dirs("."):
        r = run(["git", "rev-parse", "--is-inside-work-tree"], cwd=folder)
        if r.returncode == 0:
            r2 = run(["git", "status", "--porcelain"], cwd=folder)
            if r2.stdout.strip():
                echo(f"⚠️  {folder} 有未 commit 的檔案")
            else:
                echo(f"✅  {folder} 乾淨，沒有未 commit 的檔案")


if __name__ == "__main__":
    main()
