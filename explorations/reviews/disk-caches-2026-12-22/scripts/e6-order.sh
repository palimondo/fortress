#!/bin/bash
# e6-order.sh: one program and the component that it imports, compiled in both orders; the program's class file compared.
S=$(cd "$(dirname "$0")" && pwd) ; . "$S/lib.sh"
cd "$P/order"
for o in "a UseShapes Shapes" "b Shapes UseShapes" ; do set -- $o ; fresh $1 "$X/c/warm"
  f $1 compile $2.fss > /dev/null ; f $1 compile $3.fss > /dev/null ; echo "$2, then $3:" ; f $1 run UseShapes | grep -v JAVA_OPT | tr '\n' ' ' ; echo
  javap -v -p -cp "$X/c/$1/bytecode_cache/UseShapes.jar" UseShapes 2>/dev/null | grep 'stack = \[ class' ; done
python3 -I "$W/explorations/coordinator/tools/byte-oracle/jarcmp.py" "$X/c/a/bytecode_cache" "$X/c/b/bytecode_cache" | grep -v '^same'
