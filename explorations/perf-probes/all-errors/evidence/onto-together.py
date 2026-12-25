"""onto-together.py <worktree>: resolves the conflicts of probe/all-errors with probe/together (section 6 of REPORT.md).

    git merge --no-commit --no-ff probe/all-errors      # in the worktree, on probe/together
    python3 onto-together.py <worktree>

It takes each conflict by what its two sides hold, whichever is first, and stops at one that it does not know. It stages
what it resolved and commits nothing."""
import io, re, subprocess, sys

TREE = sys.argv[1].rstrip("/")
SRC = "ProjectFortress/src/com/sun/fortress/"


class Unknown(Exception):
    pass


def code_gen(mine, theirs):
    if "os.generateAnOverloadDefinition(s2, cw)" in mine and "os.generateAnOverloadDefinition(cw)" in theirs:
        mine = re.sub(r"(?m)^ *String s = name\.stringName\(\);\n *String s2 = [^\n]*\n\n", "", mine)
        return mine.replace("os.generateAnOverloadDefinition(s2, cw)", "os.generateAnOverloadDefinition(cw)")
    if "Orphaned functional method" in mine and "functionalMethodWrapper(" in theirs:
        return theirs.replace("            System.err.println(", "            if (refusals.isEmpty()) System.err.println(")
    if "EachDeclaration each" in mine and "ClassPlan.SHOW" in theirs:
        return theirs.rstrip("\n") + "\n\n" + mine
    raise Unknown


def shell(mine, theirs):
    if "commandOf(tokens)" in mine:
        return mine
    raise Unknown


def resolve(path, choose):
    text = io.open(TREE + "/" + path, encoding="utf-8", newline="").read()

    def one(m):
        for mine, theirs in ((m.group(1), m.group(2)), (m.group(2), m.group(1))):
            try:
                return choose(mine, theirs)
            except Unknown:
                pass
        sys.exit("onto-together: a conflict that it does not know, in " + path + ":\n" + m.group(0)[:1500])

    text, n = re.subn(r"(?ms)^<<<<<<< [^\n]*\n(.*?)^=======\n(.*?)^>>>>>>> [^\n]*\n", one, text)
    # native-node took this class away.
    text = re.sub(r"(?m)^ *com\.sun\.fortress\.compiler\.BuiltinPrimitiveRewriter\.setEnabled\(false\);\n", "", text)
    io.open(TREE + "/" + path, "w", encoding="utf-8", newline="").write(text)
    subprocess.check_call(["git", "-C", TREE, "add", "--", path])
    print(path, n, "conflicts")


resolve(SRC + "compiler/codegen/CodeGen.java", code_gen)
resolve(SRC + "Shell.java", shell)
subprocess.check_call(["git", "-C", TREE, "rm", "-q", "--", "explorations/coordinator/tools/distance/shadow-patch.py"])
left = subprocess.check_output(["git", "-C", TREE, "diff", "--name-only", "--diff-filter=U"], text=True)
sys.exit("left: " + left if left else 0)
