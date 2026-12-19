#!/bin/sh
# Удалить старые версии сайта (папки vN на ветке gh-pages) — только по просьбе Игоря.
#   sh tools/prune_versions.sh v7 v8 v9
# Папки убираются из gh-pages, строки — из versions.txt, список versions.html пересобирается.
# Сами версии остаются в истории git (их можно вернуть из старых коммитов gh-pages).
set -e
[ $# -gt 0 ] || { echo "укажи версии: sh tools/prune_versions.sh v7 v8"; exit 1; }
git fetch -q origin gh-pages
G=origin/gh-pages
TMP=$(mktemp -d)
export GIT_INDEX_FILE=$TMP/index
esc(){ sed 's/&/\&amp;/g; s/</\&lt;/g; s/>/\&gt;/g'; }
add(){ git update-index --add --cacheinfo 100644,"$(git hash-object -w "$1")","$2"; }
git read-tree $G
git rm -r -q --cached --ignore-unmatch "$@" >/dev/null
git show $G:versions.txt > $TMP/all.txt
git show $G:version.txt > $TMP/version.txt
: > $TMP/versions.txt
while IFS='|' read -r v rest; do
  keep=1; for d in "$@"; do [ "$v" = "$d" ] && keep=0; done
  [ $keep = 1 ] && echo "$v|$rest" >> $TMP/versions.txt
done < $TMP/all.txt
{
  echo '<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Версии игры</title>'
  echo '<style>body{font:18px/1.5 system-ui,sans-serif;max-width:640px;margin:24px auto;padding:0 16px;background:#fffaf0;color:#3b2a1f}a{color:#2f80ed;font-weight:700}li{margin:10px 0}small{color:#8a7a6a}</style>'
  echo '<h1>Версии игры</h1><p><a href="./">Актуальная версия</a> <small>'"$(cut -d'|' -f1 $TMP/version.txt)"'</small><br>'"$(cut -d'|' -f2- $TMP/version.txt | esc)"'</p><h2>Прошлые версии</h2><ul>'
  (tac $TMP/versions.txt 2>/dev/null || tail -r $TMP/versions.txt) | while IFS='|' read -r v d t; do echo "<li><a href=\"$v/\">$v</a> <small>$d</small><br>$(echo "$t" | esc)</li>"; done
  echo '</ul>'
} > $TMP/versions.html
add $TMP/versions.txt versions.txt; add $TMP/versions.html versions.html
C=$(git commit-tree "$(git write-tree)" -p $G -m "Удалены старые версии сайта: $*")
rm -rf "$TMP"
git push -q origin "${C}:refs/heads/gh-pages"
MB=$(( $(git ls-tree -r -l "$C" | awk '{s+=$4} END {print s}') / 1048576 ))
echo "Удалены: $*. Размер сайта: $MB МБ."
