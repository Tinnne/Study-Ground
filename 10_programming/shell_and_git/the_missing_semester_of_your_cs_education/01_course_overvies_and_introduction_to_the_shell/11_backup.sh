#!/bin/bash

if [ $# -eq 0 ]; then
    echo "No files given as argument" >&2
    exit 2
fi

today=$(date +%F)

for file in "$@"; do
    if [ -f "$file" ]; then
        base="${file%.*}"
        ext="${file##*.}"
        cat "$file" > "$base-$today.$ext"
    else echo "$file does not exist" >&2
    fi
done
