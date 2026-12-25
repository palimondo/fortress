#!/bin/bash
# first.sh NAME...: the earliest commits by date that add or remove a use of the name, those without a parent marked
cd /home/user/fortress-dead-code
for n in "$@"; do echo "## $n"; git log a874948ac --full-history -m -S"$n" --format='%ad %h %an [%p] | %s' --date=iso -- ProjectFortress/src ProjectFortress/astgen bin build.xml 2>/dev/null | sort -u | cut -c1-190 | head -${N:-4}; done
