#!/bin/zsh
# B 级简档硬性项检查：文件存在、顶部字段表、拿租者表行数、带源数字、变更日志、阶段
for f in "$@"; do
  [ -f "$f" ] || { echo "MISSING $f"; continue; }
  fields=$(grep -cE '^\| (类型|阶段|所属环节|共识程度|距缓解时间|持久性评分) \|' "$f")
  rent=$(awk '/^## 谁拿租/{p=1;next} /^## /{p=0} p' "$f" | grep -cE '^\| [^-|]' )
  src=$(grep -oE 'https?://' "$f" | wc -l | tr -d ' ')
  log=$(grep -c '变更日志' "$f")
  stage=$(grep -E '^\| 阶段 \|' "$f" | sed -E 's/【推断】|【假设】|\*\*//g' | cut -c1-70)
  printf '%-45s lines=%3s fields=%s rent_rows=%2s urls=%3s log=%s | %s\n' "$f" "$(wc -l < "$f" | tr -d ' ')" "$fields" "$rent" "$src" "$log" "$stage"
done
