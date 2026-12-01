#!/bin/bash

if [ $# -ne 1 ]; then
    echo "Usage: $0 filename" >&2
    exit 2
fi

file=$1

if [ -f "$file" ]; then
    echo "$file exists"
else
    echo "$file does not exist"
fi
