#!/bin/bash
# who.sh NAME [NAME...]: where a name stands today, whether the team had it, and the commits that added or removed a use of it
T=/home/user/fortress-dead-code; cd $T
for n in "$@"; do
  echo "##### $n"
  echo "-- today:"; git grep -nwF -- "$n" -- ProjectFortress Library bin build.xml ':!ProjectFortress/third_party' ':!ProjectFortress/src/com/sun/fortress/nodes' | cut -c1-190 | head -${LIM:-14}
  echo "-- at a874948ac: $(git grep -wF -c -- "$n" a874948ac -- ProjectFortress Library bin build.xml ':!ProjectFortress/third_party' | cut -d: -f2- | head -8 | tr '\n' ' ')"
  echo "-- history:"; git log a874948ac --full-history --min-parents=1 --reverse -S"$n" --format='%h %ad %an | %s' --date=short -- ProjectFortress/src ProjectFortress/astgen 2>/dev/null | cut -c1-170 | (head -${H:-6}; echo ...; tail -${H:-4}) 
done
