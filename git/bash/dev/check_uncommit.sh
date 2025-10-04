#!/bin/sh
for d in */; do
  if [ -d "$d/.git" ]; then
    cd "$d"
    if [ -n "$(git status --porcelain)" ]; then
      echo "⚠️  $d 有未 commit 的檔案"
    else
      echo "✅  $d 乾淨，沒有未 commit 的檔案"
    fi
    cd ..
  fi
done

