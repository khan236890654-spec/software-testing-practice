#!/bin/bash
cd "$(dirname "$0")"

printf "1\n3\n9\n10\n20\n100\n" > /tmp/num.txt

echo "原文件顺序："
cat /tmp/num.txt

echo
echo "sort（不加 -n）—— 按字符逐个比较："
sort /tmp/num.txt

echo
echo "sort -n（按数值）—— 真正的从小到大："
sort -n /tmp/num.txt
