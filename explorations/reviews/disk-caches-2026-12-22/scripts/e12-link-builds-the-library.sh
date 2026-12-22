#!/bin/bash
# e12-link-builds-the-library.sh: fortress link of a program over an empty caches folder, in place of the library order.
S=$(cd "$(dirname "$0")" && pwd) ; . "$S/lib.sh"
q () { echo "\$ fortress ${*:2}" ; f "$@" | grep -v JAVA_OPT | cut -c1-260 | head -${H:-8} ; }
rm -rf "$X/c/ln" ; mkdir -p "$X/c/ln" "$X/lnk" ; cd "$X/lnk" ; cp "$P/order/"* .
q ln link UseShapes.fss ; ls "$X/c/ln/bytecode_cache" ; q ln run UseShapes
echo "=== the library's jars against the library order's"
python3 -I "$W/explorations/coordinator/tools/byte-oracle/jarcmp.py" "$BASE/default_repository/caches/bytecode_cache" "$X/c/ln/bytecode_cache" | cut -c1-200 | grep -v '^same'
echo "=== the body of Shapes edited, then link, then run" ; sleep 1 ; sed -i 's/n + n/n + n + 1000/' Shapes.fss ; q ln compile UseShapes.fss ; q ln run UseShapes ; q ln link UseShapes.fss ; q ln run UseShapes
