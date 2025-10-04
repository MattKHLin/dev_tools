#!/bin/bash
# list_branches.sh
# 列出每個資料夾的本地 branch 與遠端 branch

for folder in */; do
  cd "$folder" || continue
  if git rev-parse --is-inside-work-tree > /dev/null 2>&1; then
    local_branch=$(git rev-parse --abbrev-ref HEAD)
    echo "=== $folder ==="
    echo "Local branch: $local_branch"
    echo "Remote branches:"
    git ls-remote --heads origin | awk '{print $2}' | sed 's|refs/heads/||'
    echo ""
  else
    echo "=== $folder ==="
    echo "Not a git repo"
    echo ""
  fi
  cd ..
done

