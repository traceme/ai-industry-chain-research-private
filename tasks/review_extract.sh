#!/bin/zsh
# 用法: tasks/review_extract.sh constraints/Cxx-slug.md  — 审核用摘录与结构、URL 检查
f="$1"
echo "################ $f"
echo "lines: $(wc -l < $f)  maxlinelen: $(awk '{ if (length($0)>m) m=length($0) } END {print m}' $f)  来源: $(grep -o '来源：' $f | wc -l)  未核实: $(grep -o '未核实' $f | wc -l)  假设: $(grep -o '【假设】' $f | wc -l)"
echo "sections: $(grep '^## ' $f | sed 's/^## //' | cut -c1-6 | tr '\n' '|')"
echo "--- 摘要 ---"; awk '/^## 摘要/{p=1;next} /^\| 字段/{p=0} p' $f | cut -c1-420
echo "--- 阶段/距缓解/持久性 ---"; grep -E '^\| (阶段|距缓解时间|持久性评分|所属环节) \|' $f | cut -c1-420
echo "--- 谁拿租 ---"; awk '/^## 谁拿租/{p=1;next} /^## 技术替代/{p=0} p' $f | grep -E '^\| ' | cut -c1-250
echo "--- 投资结论 ---"; awk '/^## 投资结论/{p=1;next} /^## 变更日志/{p=0} p' $f | cut -c1-520
echo "--- non-200 urls ---"
grep -hoE 'https?://[^]) ）>，,；;]*' $f | sort -u | while read -r u; do c=$(curl -s -o /dev/null -w '%{http_code}' -L --max-time 10 -A 'Mozilla/5.0' "$u" 2>/dev/null || echo ERR); case "$c" in 200|202|301|302) ;; *) echo "$c $u";; esac; done
echo "total urls: $(grep -hoE 'https?://[^]) ）>，,；;]*' $f | sort -u | wc -l)"
