#!/bin/bash
# check_branch_by_tag.sh
# 檢查每個資料夾的 local branch commit 是否跟 folder 名稱的遠端 tag commit 一樣

# 檢查是否提供 branch 名稱 和 version 
if [ -z "$1" ] ; then
  echo "❌ 請輸入 version"
  echo "用法: $0 <version>"
  exit 1
fi

projects=(
"amba.s6l-6.33.xx"
"amba.cv22.obm_v2-6.37.xx"
"amba.cv22.odm-6.371.xx"
"amba.cv2.ms-6.36.xx"
"amba.cv25-6.34.xx"
"amba.cv25.sd-6.35.xx"
"sav539_v4-6.43.xx"
"sav53x-5.41.xxxx"
"sav530g_v2-6.44.xx"
)

create_tag_name()
{
  version=$2
    for project in "${projects[@]}"; do
        #echo "project: $project"
        if [[ "$project" == *"$1"* ]]; then

            # check project name with xxxx
            if [[ "$project" == *"xxxx"* ]]; then
                branch_name=${project/xxxx/60$version}
                echo "$branch_name" 
                return
            fi

            branch_name=${project/xx/$version}
            #echo "branch_name2: $branch_name"
            echo "$branch_name" 
            return
        fi

    done
    echo ""
}

for folder in */; do
  cd "$folder" || continue

  branch=$(basename "$folder")
  git fetch origin "$branch" --quiet

  if git rev-parse --is-inside-work-tree > /dev/null 2>&1; then
    local_branch=$(git rev-parse --abbrev-ref HEAD)
    #remote_branch=$(basename "$folder")   # 用 folder 名稱當遠端 branch
    tag_name=$(create_tag_name $branch $1)

    # 取得 local commit id
    local_commit=$(git rev-parse "$local_branch")

    # 取得 remote tag commit id
    remote_commit=$(git rev-list -n 1 $tag_name)

    echo "=== $folder ==="
    echo "Local branch: $local_branch ($local_commit)"
    echo "Remote tag: $tag_name ($remote_commit)"

    if [ "$local_commit" = "$remote_commit" ]; then
      echo "✅ 同步"
    else
      echo "⚠️ 不同步"
      # 列出remote 比較新的commit message
      echo "remote commit"
      new_commits=$(git log HEAD..origin/"$branch" --oneline)
      echo "$new_commits"
    fi
  else
    echo "=== $folder ==="
    echo "Not a git repo"
  fi

  cd ..
done

