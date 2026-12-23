#!/bin/bash
# T=TREE X=SCRATCH judged.sh : the check of judge_run.py beside what `fortress run` does today, on the cases of a changed component.
. "$(dirname "$0")/lib.sh" ; echo "TREE $(basename "$T"), stamp $(cut -c1-12 "$T/ProjectFortress/build/implementation.stamp")"
j () { python3 -I "$HERE/judge_run.py" "$FORTRESS_CACHES" "$1" "$T/ProjectFortress/build/implementation.stamp" ; }
for how in compile link ; do D j$how ; C j$how ; cp "$P"/order/* . ; q link UseShapes.fss ; [ $how = compile ] && { sed -i 's/(21)/(22)/' UseShapes.fss ; q compile UseShapes.fss ; } ; echo ; echo "== UseShapes was made by: fortress $how"
  j UseShapes ; f run UseShapes ; sed -i 's/double(/twice(/' Shapes.fsi Shapes.fss ; say "double is twice now, in the api too" ; f compile Shapes.fss ; j UseShapes ; f run UseShapes ; done
exit 0
