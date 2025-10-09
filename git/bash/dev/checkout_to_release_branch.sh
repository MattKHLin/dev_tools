#!/bin/bash
# checkout_to_release_branch.sh
# 將每個資料夾的本地 branch 切到 release branch

# if [ "$#" -ne 1 ]; then
#   echo "Usage: $0 <branch_name>"
#   exit 1
# fi

# remvoe folder name with /


for folder in */; do
  cd "$folder" || continue

  # remvoe folder name end with /
  echo "=== ${folder%?} ==="
  BRANCH_NAME="origin/release/${folder%?}"
  echo $BRANCH_NAME
  git checkout $BRANCH_NAME
  
  # pull latest code 
  git pull

 # show current branch
  git branch

  cd ..
done
