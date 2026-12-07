#!/bin/bash

TARGET="scanme.nmap.org"
LOG_FILE="system_check.log"

echo "System Check Report"
echo "------------------"

if ping -c 1 -W 3 "$TARGET" > /dev/null 2>&1; then
    echo "Website is reachable."
    echo "Website is reachable." >> "$LOG_FILE"
else
    echo "Website is not reachable."
    echo "Website is not reachable." >> "$LOG_FILE"
fi

if [ -d "$HOME/week4" ]; then
    echo "Week4 folder exists."
    echo "Week4 folder exists." >> "$LOG_FILE"
else
    echo "Week4 folder does not exist."
    echo "Week4 folder does not exist." >> "$LOG_FILE"
fi
