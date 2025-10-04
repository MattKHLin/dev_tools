#!/bin/sh
for d in */; do
  if [ -d "$d/.git" ]; then
    cd "$d"

    echo "$d"
    #get branch name and latest commit
    commit_message=$(git log -1 --oneline)
    echo "$commit_message"

    cd ..
  fi
done

