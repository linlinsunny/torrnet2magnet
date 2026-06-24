#!/bin/bash
# A wrapper script to convert selected .torrent files to magnet links and copy to clipboard.

# Get the directory of the current script
DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
PYTHON_SCRIPT="$DIR/torrent_to_magnet.py"

magnets=()
count=0

for file in "$@"; do
    if [[ "$file" == *.torrent ]]; then
        # Run python script and get the magnet link
        magnet=$(python3 "$PYTHON_SCRIPT" "$file")
        if [ $? -eq 0 ] && [ ! -z "$magnet" ]; then
            magnets+=("$magnet")
            count=$((count+1))
        fi
    fi
done

if [ $count -gt 0 ]; then
    # Join by newline and copy to clipboard
    printf "%s\n" "${magnets[@]}" | pbcopy
    
    # Notify user
    osascript -e "display notification \"已成功转换并复制了 $count 个磁力链接到剪贴板！\" with title \"种子转磁力链接\""
else
    osascript -e "display notification \"未找到有效的种子文件或转换失败。\" with title \"种子转磁力链接\""
fi
