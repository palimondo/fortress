#!/bin/bash
# Tests of spec-pdf.sh with stand-ins for the seeding and for ant: bash explorations/coordinator/tools/test_spec_pdf.sh
H=$(cd "$(dirname "$0")" && pwd) ; T=$(mktemp -d) ; trap 'rm -rf "$T"' EXIT ; bad=0
ok () { if [ "$1" = 0 ] ; then echo "ok   $2" ; else echo "BAD  $2: $(cat "$T/out")" ; bad=$((bad+1)) ; fi ; }
mkdir -p "$T/main/explorations/coordinator/tools" "$T/main/Specification/fortress" "$T/main/SpecData" && cd "$T/main"
cp "$H/spec-pdf.sh" explorations/coordinator/tools/
printf '#!/bin/bash\ngit -C "%s" worktree add -q --detach "$2" "$4"\n' "$T/main" > explorations/coordinator/tools/seed-worktree.sh
printf '#!/bin/bash\n[ ! -e fail ] || exit 1\n[ "$1" = genSource ] && { touch "$FORTRESS_HOME/SpecData/x.tex" ; exit 0 ; }\ncp text fortress.pdf ; cp text fortress.log\n' > Specification/fortress/ant
echo "one" > Specification/fortress/text ; chmod +x explorations/coordinator/tools/*.sh Specification/fortress/ant
git init -q . && git add -A && git -c user.name=t -c user.email=t@t -c commit.gpgsign=false commit -qm x
echo "not committed" > Specification/fortress/text
explorations/coordinator/tools/spec-pdf.sh base tmp/a.pdf > "$T/out" 2>&1 ; r=$? ; [ $r = 0 ] && grep -q '^one$' tmp/a.pdf ; ok $? "the PDF of the committed text"
[ -z "$(git status --porcelain -- SpecData)" ] && [ "$(git worktree list | wc -l)" = 1 ] && [ "$(ls "$T" | tr '\n' ' ')" = "main out " ] ; ok $? "nothing beside the sources of the tree that it was called in, and its own tree is gone"
git worktree add -q --detach "$T/fortress-pdf-$(git rev-parse HEAD | cut -c1-10)" HEAD
explorations/coordinator/tools/spec-pdf.sh base tmp/b.pdf > "$T/out" 2>&1 ; ok $? "a tree that a stopped run left is no hindrance"
echo "LaTeX Warning: Reference x undefined" > Specification/fortress/text ; git -c user.name=t -c user.email=t@t -c commit.gpgsign=false commit -qam y
explorations/coordinator/tools/spec-pdf.sh base tmp/c.pdf > "$T/out" 2>&1 ; [ $? = 1 ] && grep -q "Reference x undefined" "$T/out" ; ok $? "a wrong reference is said"
echo "problems: $bad" ; exit $((bad > 0))
