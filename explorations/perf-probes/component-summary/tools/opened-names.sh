#!/bin/bash
# opened-names.sh TREE: Library/List.fss compiled alone by the built tree TREE, over a copy of its caches-one, beside the
# List.jar that OneLibraryComponents.test left there: the numbers of the type variables that the checker opened differ.
PROTO=${PROTO:-$1} ; . "$(dirname "$0")/lib.sh" ; T=$1 ; export FORTRESS_LIBRARY=one ; rm -rf "$X/c/names" "$X/n1" "$X/n2" ; mkdir -p "$X/n1" "$X/n2"
cp -a "$T/default_repository/caches-one" "$X/c/names" ; cp "$X/c/names/bytecode_cache/List.jar" "$X/n1/" ; rm -f "$X"/c/names/analyzed_cache/List-*.tfs
f "$T" names compile "$T/Library/List.fss" ; cp "$X/c/names/bytecode_cache/List.jar" "$X/n2/" ; $JARCMP "$X/n1" "$X/n2"
for d in n1 n2 ; do javap -v -cp "$X/$d/List.jar" 'List$AnyList$DefaultTraitMethods' | grep -o 'E#[0-9]*' | sort -u | tr '\n' ' ' ; done ; echo
