# One file of all coded remarks, with the time, the distance, the text below, the kind, what would have served and the stretch.
import json,re
from analyse import rows
D='/tmp/claude-0/s/942566632896/scratchpad/spiral-study/'
def fix(s):
    if not isinstance(s,str): return s
    for a,b in [(r"\bhe's\b","the curator is"),(r'\bhe doesn\'t\b',"the curator doesn't"),(r'\b[Hh]e\b','the curator'),(r'\b[Hh]is\b',"the curator's"),(r'\b[Hh]im\b','the curator')]: s=re.sub(a,b,s)
    return s[:1].upper()+s[1:] if s[:11]=='the curator' else s
with open(D+'remarks.jsonl','w') as o:
    for r in rows:
        d=dict(day=r['day'],h=str(r['h']),time=r['ts'][11:19],kind=r['kind'],serve=r['serve'],stretch={'R':'reads back','U':'circles','-':''}[r['st']],says=fix(r['says']),to=r['to'],to_time=(r['tts'] or '')[5:19],seg=r['seg'],how=r['how'],sure=r['sure'],back=r['back'],chars_below=r['below'],does=fix(r['does']),needs=fix(r['needs']),when=r['when'],got=r['got'],got_chars=r['glen'],**{k:fix(r[k]) for k in('opened','work','stale','overturns','again','moots','enough')})
        o.write(json.dumps(d,ensure_ascii=False)+'\n')
print(len(rows))
