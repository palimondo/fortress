import re,os,sys,subprocess
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from split import E,split
OUT='/home/user/fortress/tmp/side-loaded-facts/'
BASE=subprocess.run(['git','-C','/home/user/fortress','rev-parse','--short=10','HEAD'],capture_output=True,text=True).stdout.strip()
# entry: (disposition, subject of the owner, fates and notes)
P={
'step':('microGPT\'s compiled step and the bounds check',{
'F-495':('rewritten in place','`RR64`\'s power at a `ZZ32` exponent: last bits by library','Every claim stays; one of C2\'s two example values is enough.'),
'F-499':('rewritten in place','the operands of microGPT\'s compiled matrix products','C1, C2, C6 stay. The counts of C3 and C4 stay only as far as C6 needs them: that the weights are views of the programs\' own, and the share of reads that the library\'s two layouts reach. C5, C7, C8: evidence and limits, in a few words. F-500 and F-512 point here.'),
'F-508':('rewritten in place','microGPT: the steady compiled step','C1 to C4 stay, as the measurement of the commit that they name (P-30, PLAN\'s "Speed." table and `tools/revival-page/README.md` cite the entry). C5 is history: cut. C6 and C7: that other boots\' figures are never differenced stays; medians, load, boot time, processor and the run\'s path are the report\'s.'),
'F-509':('removed, if the test finds no decision','the compiled ladder on one day in December','The count of one tree of 12 December. Nothing cites the entry. Test C4 and C5 for a decision before it goes whole.'),
'F-518':('removed, if the test finds no decision','walk\'s gain at climb batch 41','One pair a program on one day, about a batch that has landed; nothing cites it. P-30 and PLAN\'s "Runs." own the check of microGPT under walk.'),
'F-512':('merged into F-513','the bounds check `offset` in compiled code: where it runs and what it costs','C1 and C2 move to F-513. C3 moves as the share that the check\'s place needs, not as counts to the unit. C4, C6, C7: cut or a few words of evidence. F-499 and F-500 stay cited.'),
'F-513':('rewritten in place; takes F-512','the bounds check `offset` in compiled code: where it runs and what it costs','C1 to C5 and C7 stay as the mechanism, in as few numbers as the claim needs. C6, C8, C9: the size of the effect once, with its spread; the rest is the report\'s. C10, C11: machine, boots and flags are the report\'s; what the runs do not cover stays. Pointed to by F-514, F-515, F-516, PLAN and `representation-design/00-rungs.md`, `02-loader-pass.md`.'),
'F-514':('rewritten in place','the bounds check: a cheaper form in the library','C1, C2, C5, C6 stay. C3, C4, C8, C9: the effect once. C7, a rule of the code generator for `ZZ32` comparisons, is a second way to the same end: it stays here if the opening leads to it, else it gets an entry. Not in the tree: say so.'),
'F-515':('rewritten in place','the compiled Boolean\'s object','C1, C2, C3, C5 stay: a rule of the run time for every program. The timings once. Not in the tree: check, and say so.'),
'F-516':('rewritten in place','what the arrays\' static sizes prove of the bounds check','C1 to C3, C6 to C9 stay. C4 and C5: the effect once. C10, C11: what was not built stays; the machine and the boot are the report\'s.'),
'F-517':('rewritten in place','the JVM\'s own range checks in a compiled matrix product','C1, C3 to C5, C8, C9 stay. C7 and C11 say that two of the builds name library functions, which P-190 rules out as a design: that stays, in a few words. C6, C10, C12, C13: one size of the effect; the rest is the report\'s.'),
}),
'bench':('the CC64 benchmark, and two measurements',{
'F-511':('rewritten in place; gives claims to F-526','the two CC64 stress programs','C1 to C6, the sized `vector` and `matrix` of C14, and C19 stay: what the programs are, that they run, that both are boxed, and the boxed baseline as the measurement of its commit. C7 to C13, on the scatter and what a comparison needs, move to F-526. C15 to C18, on the second counter\'s recompilation, move to F-526. C20 to C22: the report\'s. The design documents in `representation-design/` and PLAN cite the entry for the programs and the baseline.'),
'F-526':('rewritten in place; takes F-527 and claims of F-511','the scatter of the CC64 benchmark\'s sweep times','One question: why the times scatter, what does not cause it, and what a comparison needs because of it. C1, C6 to C10 stay; C2 to C5 as far as each excluded cause needs its ground in a few words. The opening must also lead a reader to the late compilations and to the advice of F-511\'s C13.'),
'F-527':('merged into F-526','the scatter of the CC64 benchmark\'s sweep times','C1, C2, C3 and C7 move. The counts of C5 and the method names of C6 are the report\'s.'),
'F-528':('rewritten in place; takes F-529','the CC64 benchmark: allocation and the collector\'s share','C1, C3 and C6 stay; of C2, C4 and C5 what C6 needs.'),
'F-529':('merged into F-528','the CC64 benchmark: allocation and the collector\'s share','C1 and C5 move, with the reason of C2 in a few words. C3 and C4: test for a decision.'),
'F-520':('rewritten in place','a written-bit test at each array read','C1, C3, C4, C5 and C7 stay: the review queue cites the entry for the question of a never-written element (R-1478). C2: the sizes of the effect once. C8: the report\'s.'),
'F-534':('rewritten in place','compact object headers','C1 stays without its commit in the opening. C5: the quote and its time go to the history; that the curator decided it stays in a few words. C6: where the flag stands, how to turn it off for one run, and that every timing before it ran without it stay. C2, C3, C4, C8, C9: the effect once; the rest is the report\'s.'),
}),
'jvm':('what the JVM and the JDK do with value classes and small elements',{
'F-530':('rewritten in place; takes F-545 and F-546','the JVM\'s flat arrays of value classes (JDK 28 EA)','One question: when is an array of a value class flat, and how large is an element. C1, C3 to C6 stay; of C2 the layout; C9 is the report\'s. `representation-design/00-rungs.md` cites F-545.'),
'F-545':('merged into F-530','the JVM\'s flat arrays of value classes (JDK 28 EA)','C1 to C3 move.'),
'F-546':('merged into F-530','the JVM\'s flat arrays of value classes (JDK 28 EA)','C1 to C3 move; C2 in a few words.'),
'F-531':('rewritten in place','the JVM\'s passing of value classes across calls (JDK 28 EA)','C1, C5, C6, C7 stay; the times and bytes of C2 to C4 once.'),
'F-533':('rewritten in place','a compiled value object as a JDK 28 value class','C1, C3 and C4 stay. "Before rung C6" names a plan: say it by what it waits for, primitive fields.'),
'F-544':('rewritten in place; takes F-541, gives C2 to F-543','the JDK\'s access modes for array elements','C1\'s first half and C3 stay. The sign extension of C1 and C2 is about how a small value is stored: it moves to F-543. The design documents 00 to 03 of `representation-design/` cite the entry: list each line that means the moved claim in `repoint.md`.'),
'F-541':('merged into F-544','the JDK\'s access modes for array elements','C1 to C3 move.'),
'F-543':('rewritten in place; takes the sign extension from F-544','small values in JVM bytecode: descriptors, instructions, extension','C1 to C3 stay.'),
'F-542':('rewritten in place, or removed if the test finds no decision','half-precision floats on the JDK','No type of the specification or the library is a half-precision float; look for the decision that C3 would change.'),
'F-535':('removed, if the test finds no decision','a method handle called from a version-50 class','Overtaken: every compiled class is written at version 69 (P-199, F-521). `.claude/skills/fortress-repo/references/sources.md` cites the entry: list the line in `repoint.md`.'),
}),
'checker':('the compiled checker, the caches and the syntax tree',{
'F-587':('rewritten in place','how often the checker checks an operand','C1, C2 and C4 stay; C3 in a few words. F-604 points here.'),
'F-588':('rewritten in place','what a component\'s check reads','C1, C2, C4 and C5 stay; C3 and C7 as evidence in a few words.'),
'F-590':('rewritten in place','a syntax tree read back from the caches','C1, C4 and C5 stay; the counts of C2 and C3 are the report\'s. F-493 points here, and the sources of the worker skill cite it.'),
'F-591':('rewritten in place','cache folders that serve nothing','Every claim stays; the line number and the commits of C2 and C3 go.'),
'F-596':('split','what the checker keeps between checks','C1 to C3 and C5 stay. C4: the numbers once. C6 and C7 count how often a gate checks the library: a second subject, which changes with the gate; test it for a decision, and give it an entry only if one turns on it. C8 to C10, the checker\'s share of a compile\'s time, are a third subject: the same test.'),
'F-619':('rewritten in place','which tree of a compile states a component\'s facts','C1, C3 to C5 stay; C2 with one example. Check each claim against F-630, which describes the published facts as built since.'),
'F-621':('rewritten in place','the cost of a comparison by the overloading oracle','C1 to C5 stay; the prototype\'s times of C6 and C7 only as far as C5 needs them. F-444 points here.'),
'F-626':('rewritten in place, or stays as it is','the equality of syntax-tree nodes','Every claim stays.'),
}),
'runtime':('the specification, the library\'s numbers, the class files and the team\'s tools',{
'F-523':('rewritten in place','the specification on reading an element that was never written','C1 to C3, C5 and C6 stay. C4, C7 and C8 are evidence of the text\'s age: the file lines go, what dates it stays.'),
'F-524':('rewritten in place','`hashCode` and `hash`','C1 to C3 stay without line numbers; C4 in a few words. PLAN cites the entry.'),
'F-584':('rewritten in place','forwarding methods in the compiled library','C1 to C4 stay; the count once, tied to its commit. Climb batch 46, which has not landed as this plan is written, brings the seven passes that decide a class\'s methods into one: write the entry for the base, and name in `proposals.md` each word that this makes false.'),
'F-585':('rewritten in place','the size of dispatch methods against the inlining limit','C1, C5 to C7 stay; C2 to C4 as the share and the limit. Pointers F-302 and F-501 stay.'),
'F-593':('rewritten in place','run-time descriptors and variance','C1 to C5 stay; line numbers go.'),
'F-597':('rewritten in place','a program\'s own integer type','C1, C2, C4, C7 and C9 stay; C3 as the share that works. C5 and C6 are pointers to F-324 and F-622. C8 in a few words. PLAN and the review queue cite the entry.'),
'F-622':('rewritten in place','`=` between two numbers of the library','P-209 cites the entry, so the coordinator reads it whole at each start: each condition stays, and what no decision needs goes. Many entries and the worker skill\'s sources point here.'),
'F-625':('rewritten in place, or stays as it is','object expressions as declarations of their own','Every claim stays.'),
'F-627':('rewritten in place','the team\'s prototype of a component store','C1 to C6 stay; the commit and the file of the patch as evidence. PLAN cites the entry.'),
'F-628':('rewritten in place, or stays as it is','`HygienicRenamer`','Every claim stays. PLAN cites the entry.'),
})}
HEAD='''<!-- The plan of the chunk "{n}" ({k} entries of FACTS) of the clarity workflow's re-sort mode (tools/record-clarity/resort.md): entries that came in from probes and reviews since 2026-12-04 and that no record landing has rewritten. By the coordinator's clone, 2026-12-25, at `{b}`; review-queue item 724. -->

# The plan of the chunk "{n}": {t}

**Why this run.** The curator wants these entries put through the same process as the batches' entries, "so that they don't contain what they do not need to contain. They point to reports where they need to". They "mustn't contain things that go easily out of date. They must be evergreen." So the processor, the boot time, the load, the JDK's build, flags, counts to the unit and line numbers stand in the report that the entry names, and the entry keeps the claim, its limits, and one size of an effect where a decision turns on it. A measurement stays as the measurement of the commit that it was taken at.

**The map does not know these entries.** The sorting map of 2026-12-02, its `map.json`, its section 8, `evidence/remains.md` and the checks of 2026-11-24 were made before them, so nothing there names one. This plan stands in their place: the dispositions, the owners and the fates below are the clone's, by one reading of the entries, and no source was opened for them. Where a rule of `resort.md` or a source says otherwise, the rule and the source hold, and `proposals.md` says so.

**Facts of the JVM or the JDK alone.** Whether they belong in FACTS is a question of the curator's that he has not answered (review-queue item 724). Until then none is removed for that reason: the test of `resort.md` decides, as for every other entry.

## Receivers and givers outside the chunk

None. The five chunks of this run, `step`, `bench`, `jvm`, `checker` and `runtime`, run side by side, and no claim crosses from one into another by this plan. Pointers between them stay as they stand at the base.

## The entries

'''
only=re.findall(r'^(F-\d+) ',open('un.txt').read(),re.M); seen=[]
for n,(t,D) in P.items():
    s=HEAD.format(n=n,k=len(D),b=BASE,t=t)
    s+='\n'.join('- %s: %s. Subject: %s.'%(k,d,o) for k,(d,o,_) in D.items())+'\n\n'
    for k,(d,o,f) in D.items():
        seen.append(k); ti,b=E[k]; c=[ti]+split(b)
        i=next((j for j,x in enumerate(c) if x.startswith('Detail')),None)
        if i is not None:
            # a report's heading can hold "1. ", so all after "Detail" is one claim
            c=c[:i]+[' '.join(c[i:])]
        s+='### %s\n- The plan\'s line: %s · %s: "%s".\n- Fates: %s\n- Its claims, word for word (C1 is the opening):\n\n~~~\n'%(k,k,d,o,f)+'\n'.join('C%d. %s'%(j,x) for j,x in enumerate(c,1))+'\n~~~\n\n'
    os.makedirs(OUT+n,exist_ok=True); open(OUT+n+'/plan.md','w').write(s)
    print(n,len(D),len(s))
print(sorted(set(only)-set(seen)),len(seen),len(set(seen)))
