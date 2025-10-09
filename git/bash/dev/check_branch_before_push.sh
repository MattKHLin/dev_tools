#!/bin/bash
# check_branch_before_push.sh
# 檢查每個資料夾的 local branch commit 是否跟 folder 名稱的遠端 branch commit 一樣

for folder in */; do
  cd "$folder" || continue

  branch=$(basename "$folder")
  git fetch origin "$branch" --quiet

  if git rev-parse --is-inside-work-tree > /dev/null 2>&1; then
    local_branch=$(git rev-parse --abbrev-ref HEAD)
    remote_branch=$(basename "$folder")   # 用 folder 名稱當遠端 branch

    # 取得 commit id
    #local_commit=$(git rev-parse "$local_branch")
    local_commit=$(git rev-parse HEAD^)
    #remote_commit=$(git ls-remote origin "$remote_branch" | awk '{print $1;exit}')
    remote_commit=$(git ls-remote origin "$remote_branch" | grep "refs/heads/$remote_branch$" | awk '{print $1}')

    echo "=== $folder ==="
    echo "Local branch: $local_branch ($local_commit)"
    echo "Remote branch: $remote_branch ($remote_commit)"

    if [ "$local_commit" = "$remote_commit" ]; then
      echo "✅ 同步"
    else
      echo "⚠️ 不同步"
      # 列出remote 比較新的commit message
      new_commits=$(git log HEAD..origin/"$branch" --oneline)
      echo "$new_commits"
    fi
  else
    echo "=== $folder ==="
    echo "Not a git repo"
  fi

  cd ..
done

