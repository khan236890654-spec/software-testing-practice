#!/bin/bash
cd "$(dirname "$0")"

echo "【第1步】直接排序 —— 看不出东西，每行都不一样"
grep ERROR app.log | sort | head -3
echo
echo "【第2步】sed 删掉『 - 』前面的内容，只留消息"
grep ERROR app.log | sed 's/.* - //' | head -3
echo
echo "【第3步】sort 排序：相同的内容会挨在一起"
grep ERROR app.log | sed 's/.* - //' | sort | head -4
echo
echo "【第4步】uniq -c：把相邻重复的合并并计数"
grep ERROR app.log | sed 's/.* - //' | sort | uniq -c | head -4
echo
echo "【第5步】sort -rn：按数字从多到少排"
grep ERROR app.log | sed 's/.* - //' | sort | uniq -c | sort -rn | head -5
