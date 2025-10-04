#!/bin/bash
# 用法: ./make_dev.sh <branch_name>
# 例如: ./make_dev.sh amba.s6l

if [ -z "$1" ]; then
  echo "❌ 請輸入 branch 名稱"
  echo "用法: $0 <branch_name>"
  exit 1
fi

dev_branch=$1


for folder in */; do
  cd "$folder" || continue
  branch=$(basename "$folder")
  git fetch origin "release/$branch"
  git checkout -B "$dev_branch" "origin/$branch"
  #git checkout -f ${branch}
  git lfs pull
  git lfs checkout
  git reset HEAD
  git checkout .
  git merge --no-edit origin/release/${branch}
  cd ..
done
