import re,os,sys,subprocess
sys.path.insert(0,'/tmp/claude-0/s/942566632896/scratchpad/what-grows/sideloaded')
src=open('/tmp/claude-0/s/942566632896/scratchpad/what-grows/sideloaded/split.py').read()
m=re.search(r'def split\(.*?(?=\n\S|\Z)',src,re.S); exec('import re\n'+m.group(0))
OUT='/home/user/fortress/tmp/read-whole-facts/'
R='/home/user/fortress/explorations/coordinator/'
BASE=subprocess.run(['git','-C',R,'rev-parse','--short=10','HEAD'],capture_output=True,text=True).stdout.strip()
E={}
for x in re.finditer(r'^- (F-\d+) \*\*(.*?)\*\* (.*)$',open(R+'FACTS.md').read(),re.M): E[x.group(1)]=(x.group(2),x.group(3))
P={
'step':('what microGPT\'s compiled step costs, and where its values live',{
'F-489':('rewritten in place','where the time of microGPT\'s compiled step went, at one commit','P-186 cites it for the matrix product\'s share, P-193 for the collector\'s pauses and the bytes of number boxes: these stay, as the measurement of the commit that the entry names. Each other part of the split once, with its share. What later work changed (F-506, F-507) stays as a pointer. The second probe\'s recordings, the machine, the load, the flags and the code lines are the report\'s.'),
'F-491':('rewritten in place','microGPT compiled against the one library','P-7, P-8, P-33 and P-198 cite it for the claim that the three programs compile and run. That and what does not hold with it stay. How often each check was seen, by which script and on which tree: one line of evidence.'),
'F-497':('rewritten in place','the `double[]` store under boxed reads: what it gains','P-84, P-85 and P-193 cite it: the store gains nothing while reads return boxes, and the loader\'s way names a library class, which P-190 rules out as a design. Both stay, with the three semantics that the prototypes drop. The sessions, spreads, machine and loads are the report\'s.'),
'F-498':('rewritten in place','plain against volatile element access with the transaction asked','P-193 cites it for the share of the step. The share, its form and its limits stay; the milliseconds, the rounds, the machine and the load are the report\'s.'),
'F-502':('rewritten in place','the team\'s traces of unboxing','P-191 and P-192 rest on it, on each of its three traces and on the specification\'s note: every trace stays with what it says and leaves out. The line numbers go; how the optimizer failed in a few words.'),
'F-519':('rewritten in place','the places that hold the built-in types\' representations','P-204 cites it for the number of places. The list of the places stays, each by its class and method and in a few words, since the work on P-192 starts from it; the line numbers go. Climb batch 46, which has not landed as this plan is written, brings a table of which types cross into Java: write the entry for the base, and name in `proposals.md` each word that this makes false.'),
}),
'classes':('class files, their names and frames, the store of components',{
'F-536':('rewritten in place','the frames fix for the class under construction','P-199 and P-200 cite it. It describes a scratch patch, and the registry that landed took its place (F-521, P-200). What the two decisions need stays: which classes fell back, and that the fix ended it. Test the rest for a decision; the suites\' counts, the class lists and the byte comparisons are the report\'s.'),
'F-537':('rewritten in place','what the frames registry answers, and its costs','P-200 cites it for the answers and the costs: both stay. That a registry built on it landed stays as the pointer to F-521.'),
'F-538':('rewritten in place','the size of the compiled names','P-194 cites it: the share of the bytes, what the codes save and where the cost falls stay. The exact byte counts, the script and the `unzip` run are the report\'s.'),
'F-646':('rewritten in place','the one reader and writer of compiled names','P-194 cites it for the one encoder and decoder. The two spellings, the choices that a later worker would get wrong and the limits stay; what the method names say already goes.'),
'F-589':('rewritten in place','the store of components','P-211 cites it for the entries named by all that they were made from. The rule, what is in the name, the limits and the choices that a later worker would get wrong stay. Climb batch 46, which has not landed as this plan is written, changes what a run checks and when a build empties the caches: write the entry for the base, and name in `proposals.md` each word that this makes false.'),
'F-634':('rewritten in place','the check of `tests/RationalTest`','P-212 cites it for the time that the check takes. The time and what it is made of stay; the host, the patches and the counts are the report\'s.'),
}),
'calls':('which declaration a compiled call runs, and what a numeral and a variance do',{
'F-443':('rewritten in place','what fails compiled against the one library where walk runs','P-33 cites it for one claim: the walls stand one behind another. That stays. The failures are open rows: a row holds its message, its cause and its workaround, so here each stays as its symptom in a few words with its number, sorted by what a program sees (dies, gives another value, is refused). A failure whose row is closed goes.'),
'F-444':('rewritten in place, or split','the set over which a compiled call dispatches','P-182 cites it for the covered declaration that names the api\'s wider one. It is the longest entry that the coordinator reads whole. The rule of the set, the cover, the choice that a later worker would get wrong and the limits with their rows stay. If the set and the cover answer two questions and change apart, split them, and say in `repoint.md` which one P-182 means. The tests by name: those that hold the rule, not all.'),
'F-592':('rewritten in place','a covariant trait\'s value in a wider instance, compiled','P-62 cites it for the call that dies and the match that misses without an error: both stay, with the choice that a later worker would get wrong.'),
'F-599':('rewritten in place','a numeral beside a value in a call','P-173 cites it for the power\'s exponent. P-173 holds the rule itself with its examples, so an example that both hold stays only there, and here what the tree does beyond it: where the numeral converts, the places in the code, the departures with their rows, and the worker\'s choice that is not decided.'),
}),
}
HEAD='''<!-- The plan of the chunk "{n}" ({k} entries of FACTS) of the clarity workflow's re-sort mode (tools/record-clarity/resort.md): entries that a decision cites, so that the coordinator reads them whole at each start, and that came in after the workflow's last run of 2026-12-04. By the coordinator's clone, 2026-12-25, at `{b}`; review-queue item 724. -->

# The plan of the chunk "{n}": {t}

**Why this run.** The coordinator reads these entries whole at each start, since a decision of the curator's cites them. Each has passed a record landing, which brings an entry in line with its batch, and none has passed this workflow. The curator wants entries "so that they don't contain what they do not need to contain. They point to reports where they need to". They "mustn't contain things that go easily out of date. They must be evergreen." So the processor, the boot time, the load, the JDK's build, flags, counts to the unit and line numbers stand in the report that the entry names. The entry keeps the claim, its limits, and one size of an effect where a decision turns on it. A measurement stays as the measurement of the commit that it was taken at.

**What the decision takes from an entry stays in it,** with its conditions. The line below names it. POSITIONS itself does not change here.

**The map does not know these entries.** The sorting map of 2026-12-02 and the checks of 2026-11-24 were made before them. This plan stands in their place: the subjects and the fates below are the clone's, by one reading of the entries, and no source was opened for them. Where a rule of `resort.md` or a source says otherwise, the rule and the source hold, and `proposals.md` says so.

## Receivers and givers outside the chunk

None. The chunks `step`, `classes` and `calls` run side by side, and no claim crosses from one into another by this plan. The five chunks of `tmp/side-loaded-facts/` were rewritten on the same evening, so an entry that one of these points to can read otherwise by now: look at it in `FACTS.md`.

## The entries

'''
for n,(t,D) in P.items():
    s=HEAD.format(n=n,k=len(D),b=BASE,t=t)
    s+='\n'.join('- %s: %s. Subject: %s.'%(k,d,o) for k,(d,o,_) in D.items())+'\n\n'
    for k,(d,o,f) in D.items():
        ti,b=E[k]; c=[ti]+split(b)
        i=next((j for j,x in enumerate(c) if x.startswith('Detail')),None)
        if i is not None: c=c[:i]+[' '.join(c[i:])]
        assert ' '.join(c[1:]).replace(' ','')==b.replace(' ',''),k
        s+='### %s\n- The plan\'s line: %s · %s: "%s".\n- Fates: %s\n- Its claims, word for word (C1 is the opening):\n\n~~~\n'%(k,k,d,o,f)+'\n'.join('C%d. %s'%(j,x) for j,x in enumerate(c,1))+'\n~~~\n\n'
    os.makedirs(OUT+n,exist_ok=True); open(OUT+n+'/plan.md','w').write(s)
    print(n,len(D),len(s),sum(len(E[k][1]) for k in D))
