#!/bin/bash
# cherry-pick_from_branch.sh
# cherry-pick from a branch to local branch

# 檢查是否提供 branch 名稱
if [ -z "$1" ] ; then
  echo "❌ 請輸入 branch name"
  echo "用法: $0 <branch>"
  exit 1
fi

for folder in */; do
  cd "$folder" || continue

  branch=$(basename "$folder")
  echo "=== $branch ==="

  git fetch origin "$branch" --quiet

  if git rev-parse --is-inside-work-tree > /dev/null 2>&1; then

    source_branch=$1
    # get the brach latest commit
    source_commit=$(git rev-list -n 1 $source_branch)

    if [ -z "$source_commit" ]; then
      echo "❌ 沒有找到 $source_branch 的 commit"
      #exit 1
    fi
    git cherry-pick $source_commit
  else
    echo "=== $folder ==="
    echo "Not a git repo"
  fi

  cd ..
done

