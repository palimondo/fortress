#!/bin/bash
# string-by-date.sh PATH STRING : where the count of STRING in PATH changes, over the distinct contents of PATH by date
p=$1; s=$2
git log --full-history -m --raw --no-abbrev --date=iso-strict --format='C %h|%ad|%an|%s' a874948ac -- "$p" | awk '
/^C /{c=substr($0,3); next} /^:/{split($0,a,/[ \t]+/); if(a[5]!="D"){split(c,f,"|"); if(!(a[4] in d)||f[2]<d[a[4]]){d[a[4]]=f[2]; l[a[4]]=c}}}
END{for(b in d) print d[b] "\t" b "\t" l[b]}' | sort | while IFS=$'\t' read d b l; do n=$(git cat-file -p $b | grep -c -F -- "$s"); echo "$n $l"; done | awk '{if($1!=prev) print; prev=$1}' | cut -c1-220
