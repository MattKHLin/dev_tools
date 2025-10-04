import argparse
from common import iter_repo_dirs, run, echo

PROJECTS = [
    "amba.s6l-6.33.xx",
    "amba.cv22.obm_v2-6.37.xx",
    "amba.cv22.odm-6.371.xx",
    "amba.cv2.ms-6.36.xx",
    "amba.cv25-6.34.xx",
    "amba.cv25.sd-6.35.xx",
    "sav539_v4-6.43.xx",
    "sav53x-5.41.xxxx",
    "sav530g_v2-6.44.xx",
]


def make_tag_name(folder: str, version: str) -> str:
    for proj in PROJECTS:
        if folder in proj:
            if "xxxx" in proj:
                return proj.replace("xxxx", f"60{version}")
            return proj.replace("xx", version)
    return ""


def main():
    p = argparse.ArgumentParser(description="Compare local branch HEAD to mapped tag commit")
    p.add_argument("version", help="version number to substitute in tag template")
    args = p.parse_args()

    for folder in iter_repo_dirs("."):
        run(["git", "fetch", "origin", folder, "--quiet"], cwd=folder)
        r = run(["git", "rev-parse", "--is-inside-work-tree"], cwd=folder)
        if r.returncode != 0:
            echo(f"=== {folder} ===\nNot a git repo")
            continue

        r2 = run(["git", "rev-parse", "--abbrev-ref", "HEAD"], cwd=folder)
        local_branch = r2.stdout.strip()
        tag_name = make_tag_name(folder, args.version)

        r3 = run(["git", "rev-parse", local_branch], cwd=folder)
        local_commit = r3.stdout.strip()

        r4 = run(["git", "rev-list", "-n", "1", tag_name], cwd=folder)
        remote_commit = r4.stdout.strip()

        echo(f"=== {folder} ===")
        echo(f"Local branch: {local_branch} ({local_commit})")
        echo(f"Remote tag: {tag_name} ({remote_commit})")

        if local_commit and remote_commit and local_commit == remote_commit:
            echo("✅ 同步")
        else:
            echo("⚠️ 不同步")
            r5 = run(["git", "log", "HEAD..origin/" + folder, "--oneline"], cwd=folder)
            if r5.stdout:
                echo(r5.stdout.rstrip())


if __name__ == "__main__":
    main()
