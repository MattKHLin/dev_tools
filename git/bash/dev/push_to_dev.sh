#!/bin/bash
# push_to_dev.sh
# 將每個資料夾的本地 branch push 到 remote

do_push()
{
  for folder in */; do
    cd "$folder" || continue
    echo "=== $folder ==="
    echo "git push origin HEAD:$folder"
    #git push origin HEAD:$folder
    cd ..
  done
}

## make sure user want to run this script
echo "Do you want to run this script? (y/n)"

if ! read -r -n 1 -t 5 -p "" answer; then
  echo "Timeout. Exit."
  exit 1
fi

if [[ $answer != "y" && $answer != "Y" ]]; then
  echo "Exit."
  exit 1
else
  do_push
fi
