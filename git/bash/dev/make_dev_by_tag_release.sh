#!/bin/bash
# 用法: ./make_dev_tag_release.sh <branch_name> <version>
# 例如: ./make_dev_tag_release.sh amba.s6l 29

# 檢查是否提供 branch 名稱 和 version 
if [ -z "$1" ] || [ -z "$2" ]; then
  echo "❌ 請輸入 branch 名稱和 version"
  echo "用法: $0 <branch_name> <version>"
  exit 1
fi

projects=(
"release/amba.s6l-6.33.xx"
"release/amba.cv22.obm_v2-6.37.xx"
"release/amba.cv22.odm-6.371.xx"
"release/amba.cv2.ms-6.36.xx"
"release/amba.cv25-6.34.xx"
"release/amba.cv25.sd-6.35.xx"
"release/sav539_v4-6.43.xx"
"release/sav53x-5.41.xxxx"
"release/sav530g_v2-6.44.xx"
)

create_branch_name()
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

dev_branch=$1
version=$2

for folder in */; do
  cd "$folder" || continue
  branch=$(basename "$folder")
  branch_name=$(create_branch_name "$branch" "$version")
  echo "Processing folder: $folder, branch: $branch, branch_name: $branch_name" 

  git fetch --tags
  #check tag exist
  git fetch origin "refs/tags/$branch_name"
  if [ $? -ne 0 ]; then
    echo "❌ Tag $branch_name not found in $folder"
    cd ..
    continue
  else
    echo "✓ Tag $branch_name found, checking out..."
    #checkout branch by tag 
    git checkout -B "$dev_branch" "$branch_name"
    if [ $? -ne 0 ]; then
      echo "❌ Failed to checkout $branch_name in $folder"
      cd ..
      continue
    fi
    echo "✓ Successfully checked out $dev_branch from $branch_name"
  fi

  cd ..
done


