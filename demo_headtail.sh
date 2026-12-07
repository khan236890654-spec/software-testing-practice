#!/bin/bash
cd "$(dirname "$0")"

echo "=========== 你写的：... | sort -rn | tail -5 ==========="
grep ERROR app.log | sed 's/.* - //' | sort | uniq -c | sort -rn | tail -5

echo
echo "=========== 正确的：... | sort -rn | head -5 ==========="
grep ERROR app.log | sed 's/.* - //' | sort | uniq -c | sort -rn | head -5
