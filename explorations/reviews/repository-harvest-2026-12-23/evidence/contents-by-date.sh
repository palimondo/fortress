#!/bin/bash
# contents-by-date.sh PATH ... : when each distinct content of a path first stood in the team's history, and in whose commit.
# git log of a path stops at the conversion's cut parent links, so this reads every commit up to a874948ac.
for p in "$@"; do
echo "== $p"
git log --full-history -m --raw --no-abbrev --date=iso-strict --format='C %h|%ad|%an|%s' a874948ac -- "$p" | awk -v P="$p" '
/^C /{c=substr($0,3); next}
/^:/{ n=split($0,a,/[ \t]+/); new=a[4]; st=a[5]; if(st!="D"){ split(c,f,"|"); if(!(new in d) || f[2]<d[new]){d[new]=f[2]; l[new]=c} } else {split(c,f,"|"); print f[2] "\tDELETED\t" c}}
END{for(b in d) print d[b] "\t" substr(b,1,8) "\t" l[b]}' | sort -u | cut -c1-260
done
