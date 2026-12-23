#!/bin/bash
# component-system.sh : the component system of 2012-01-19, bin/comp/, on a tree built with component-system.patch.
# T=<that tree> X=<scratch folder> component-system.sh
. "$(dirname "$0")/lib.sh" ; rm -f $T/default_repository/caches/global.map
for x in Ralph Rita Blargh Gary Gary2 Gary3 Gary4 Old ___TMP Mona Lisa Main MonaR LisaR MonaC LisaC Both Big ; do fremove $x ; done
mkdir -p $X/comp ; cp $P/link/{Greeter.fsi,Ralph.fss,Rita.fss,Blargh.fss} $P/two-ralphs/* $X/comp ; cd $X/comp ; sleep 1 ; touch *.fss *.fsi
echo "== compile two components, each into the store"; c fcompile Ralph.fss; c fcompile Blargh.fss; c finfo Blargh; c frun Blargh
echo "== link them into Gary"; c flink Gary Ralph Blargh; c finfo Gary; c frun Gary
echo "== a name is never given twice"; c flink Gary Ralph Blargh; c fcompile Ralph.fss
echo "== the store on the disk"; (cd $BC && find Gary | sort)
echo "== a new Ralph: Gary keeps its own copy"
fremove Ralph; sed -i 's/Ralph says/The new Ralph says/' Ralph.fss; c fcompile Ralph.fss; c frun Gary
echo "== upgrade: a new component from Gary, with the new Ralph"; c fupgrade Gary2 Gary Ralph Ralph; c frun Gary2; c frun Gary
echo "== or with another implementation of the api"; c fcompile Rita.fss; c fupgrade Gary3 Gary Ralph Rita; c frun Gary3
echo "== extract a constituent"; c fextract Old Gary Ralph; c finfo Old; strings -a $BC/Old/code_pool/Ralph.class | grep says
echo "== constrain: Gary4 no longer exports Greeter"; c fconstrain Gary4 Gary Greeter; N=4 c finfo Gary4; c frun Gary4
echo "== two Ralphs in one program: Mona is linked with the old one, Lisa with the new one"
fremove Ralph; sed -i 's/The new Ralph says/Ralph says/' Ralph.fss
c fcompile Ralph.fss; c fcompile Mona.fss; c flink MonaR Ralph Mona; c fconstrain MonaC MonaR Greeter
fremove Ralph; sed -i 's/Ralph says/The new Ralph says/' Ralph.fss
c fcompile Ralph.fss; c fcompile Lisa.fss; c flink LisaR Ralph Lisa; c fconstrain LisaC LisaR Greeter
c fcompile Main.fss; c flink Both MonaC LisaC; c flink Big Both Main; c frun Big
cd $BC; for d in Big/Both/MonaC/Ralph Big/Both/LisaC/Ralph Big; do echo "$d holds: $(strings -a $d/code_pool/Ralph.class | grep says)"; done
