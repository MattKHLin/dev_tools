#!/bin/bash

for folder in */; do
  cd "$folder" || continue
  echo "$folder"
  cat ./flashfs_base/common/etc/conf.d/config_version
  cd ..
done

