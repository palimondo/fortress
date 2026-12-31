"""What the other scripts of this folder start from: numbers.py's own variables, as a module. run.sh runs them all in their order.

They are the scripts of the reader of evidence/view.md, who follows the bugs of ours and the rows that were left through the steps of the work. The classes that he set
by hand stand in klass.py, and the origins that he set by hand in orig.py. What they make on the way goes to WORK, a folder outside the tree.
"""
import io, sys, shutil, os, contextlib, collections, re, json, csv, subprocess, pickle, tempfile
TOOLS=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); S=os.path.dirname(TOOLS); REPO=os.path.abspath(S+'/../../../..')
sys.path.insert(0,TOOLS); sys.dont_write_bytecode=True
HERE=os.environ.get('WORK') or tempfile.gettempdir()+'/ledger-view'; J=HERE+'/j'; os.makedirs(HERE,exist_ok=True)
if not os.path.exists(J): shutil.copytree(S+'/judged',J)
_A=sys.argv; sys.argv=['numbers.py',J]
src=open(TOOLS+'/numbers.py').read().replace("os.path.abspath(__file__)","'"+TOOLS+"/numbers.py'")
G={'__name__':'nums','__file__':TOOLS+'/numbers.py'}
with contextlib.redirect_stdout(io.StringIO()):
    exec(compile(src,'numbers.py','exec'),G)
for k in 'V opened who order age now opens OPEN SAMPLE CLOSED faults size W share rows B hold judged ours theirs verdict area count'.split(): globals()[k]=G[k]
sys.argv=_A; sample=set(SAMPLE)
RUNGS=list(csv.DictReader(open(S+'/evidence/rungs.tsv'),delimiter='\t'))
for _r in RUNGS: _r['commit']=_r['commit'].split()[0]
git=lambda *a: subprocess.run(['git','-C',REPO,*a],capture_output=True,text=True).stdout
