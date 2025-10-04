#!/bin/sh
for d in */; do
  if [ -d "$d/.git" ]; then
    cd "$d"
    echo "===== $d ====="
    git show --pretty=""

    echo ""
    echo ""

    cd ..
  fi
done

