#!/bin/bash
# same-trees.sh <dump dir A> <dump dir B>
# Compares the checked trees that two runs of run-probe.sh wrote with -Dclg.dump=DIR: each unit's
# whole tree after the type check, with every type, overloading, coercion and static argument that
# the checker put into it. Source places are masked: a type's equality does not read them, so a
# memo of types, the tree's own among them, may answer with an equal type from another place.
# A size that the checker opened from a value has a name with a running number (n#65,
# Formula.openedSizeName), so a question asked fewer times shifts the later ones: the numbers are
# read in the order of their first appearance.
# Prints one line a unit; exits 1 if a unit differs.
st=0
mask() { zcat "$1" | sed -E 's/ *@("[^"]*":)?[0-9]+:[0-9]+(~[0-9]+(:[0-9]+)?)?//g' | perl -pe 's/#(\d+)"/"#" . ($m{$1} ||= ++$i) . "\""/ge' ; }
for f in "$1"/*.gz ; do
    b=$(basename "$f")
    x=$(mask "$f" | sha256sum | cut -c1-16) ; y=$(mask "$2/$b" | sha256sum | cut -c1-16)
    raw=$(cmp -s <(zcat "$f") <(zcat "$2/$b") && echo "places too" || echo "places apart")
    if [ "$x" = "$y" ] ; then echo "same    $b $x, $raw" ; else echo "DIFFERS $b $x $y" ; st=1 ; fi
done
exit $st
