#!/bin/bash
# linker.sh : what the team's linker of 2012 and the parser's compound component do today. T=<built tree> X=<scratch folder> linker.sh
. "$(dirname "$0")/lib.sh" ; rm -f $T/default_repository/caches/global.map ; mkdir -p $X/link ; cp $P/link/* $X/link ; cd $X/link ; sleep 1 ; touch *.fss *.fsi
echo "=== 1. Ralph exports the api Greeter; nothing tells the linker"; f link Blargh.fss
echo "=== 2. alink: Greeter is implemented by Ralph, for everybody"; c tlink alink Greeter Ralph; f link Blargh.fss; f run Blargh
echo "=== 3. clink: for the component Second, by Rita"; c tlink clink Second Greeter Rita; f link Second.fss; f run Second; f run Blargh
echo "=== 4. an api with a trait and an object"; c tlink alink Colors Paint; f link UsePaint.fss; N=4 f run UsePaint
echo "=== 5. the program of 2 is edited and linked again"; sleep 1; sed -i 's/who is there/who is it/' Blargh.fss; f link Blargh.fss; N=4 f run Blargh
echo "=== 6. compound components, as the parser takes them"
f compile Gary.fss; f link Gary.fss; unzip -l $BC/Gary.jar | tail -3; N=3 f run Gary; f compile Lost.fss; f compile Gary2.fss
