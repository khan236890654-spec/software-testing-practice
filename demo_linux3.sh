#!/bin/bash
cd "$(dirname "$0")"

echo "=========== 1. 权限 ==========="
echo "创建一个空文件："
touch test_perm.txt
ls -l test_perm.txt

echo
echo "chmod 755 之后："
chmod 755 test_perm.txt
ls -l test_perm.txt

echo
echo "chmod 644 之后："
chmod 644 test_perm.txt
ls -l test_perm.txt

rm -f test_perm.txt

echo
echo "=========== 2. 进程 ==========="
echo "Git Bash 里的 ps（只显示当前终端的进程）："
ps
echo
echo "找 python 进程（Windows 下用 tasklist 更准）："
tasklist 2>/dev/null | head -5

echo
echo "=========== 3. 端口 ==========="
echo "查看所有 LISTENING 的端口（前 8 行）："
netstat -ano | grep LISTENING | head -8
