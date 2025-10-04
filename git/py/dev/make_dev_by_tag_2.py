import argparse
from common import iter_repo_dirs, run, echo

PROJECTS = [
    "release/amba.s6l-6.33.xx",
    "release/amba.cv22.obm_v2-6.37.xx",
    "release/amba.cv22.odm-6.371.xx",
    "release/amba.cv2.ms-6.36.xx",
    "release/amba.cv25-6.34.xx",
    "release/amba.cv25.sd-6.35.xx",
    "release/sav539_v4-6.43.xx",
    "release/sav53x-5.41.xxxx",
    "release/sav530g_v2-6.44.xx",
]


def make_branch_name(folder: str, version: str) -> str:
    for proj in PROJECTS:
        if folder in proj:
            if "xxxx" in proj:
                return proj.replace("xxxx", f"60{version}")
            return proj.replace("xx", version)
    return ""


def main():
    p = argparse.ArgumentParser(description="Create dev branch from tags per mapping (release/*)")
    p.add_argument("dev_branch", help="dev branch name to create")
    p.add_argument("version", help="version number to substitute in tag template")
    args = p.parse_args()

    for folder in iter_repo_dirs("."):
        branch_name = make_branch_name(folder, args.version)
        echo(f"Processing folder: {folder}, branch: {folder}, branch_name: {branch_name}")
        if not branch_name:
            continue

        run(["git", "fetch", "--tags"], cwd=folder)
        r = run(["git", "fetch", "origin", f"refs/tags/{branch_name}"], cwd=folder)
        if r.returncode != 0:
            echo(f"❌ Tag {branch_name} not found in {folder}")
            continue
        else:
            echo("✓ Tag found, checking out...")
            r2 = run(["git", "checkout", "-B", args.dev_branch, branch_name], cwd=folder)
            if r2.returncode != 0:
                echo(f"❌ Failed to checkout {branch_name} in {folder}")
                continue
            echo(f"✓ Successfully checked out {args.dev_branch} from {branch_name}")


if __name__ == "__main__":
    main()
