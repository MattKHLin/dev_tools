#!/bin/bash
# checkout_branch.sh
# 將每個資料夾的本地 branch 切到指定的branch

if [ "$#" -ne 1 ]; then
  echo "Usage: $0 <branch_name>"
  exit 1
fi

BRANCH_NAME=$1  

for folder in */; do
  cd "$folder" || continue
  echo "=== $folder ==="
  git checkout $BRANCH_NAME

 # show current branch
  git branch

  cd ..
done
