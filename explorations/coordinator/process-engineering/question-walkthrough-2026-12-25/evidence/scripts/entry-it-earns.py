import re,subprocess
src=open('entry-it-earns-count.py').read()
src=src.replace("rows.append((d,slug,'NONE?' if none else 'HAS',f'{new} '+txt[:260]))","rows.append((d,slug,'NONE?' if none else 'HAS',txt))").split("rows.sort()")[0]
exec(src)
have=[r for r in rows if r[2] not in('NOFILE','NOSECTION')]
empty=[r for r in have if not re.search(r'\*\*[^*]{15,}\*\*',r[3]) and not re.search(r'\bF-\d+',r[3])]
nonew=[r for r in have if re.search(r'\bno new (entry|fact)',r[3],re.I)]
echo=[r for r in have if re.search(r'\bearns?\b',r[3],re.I)]
print(len(rows),'files',len(have),'neither an entry nor a rewrite:',[(r[0],r[1],r[3][:200]) for r in empty])
print('no new entry:',len(nonew))
for r in nonew:
    m=re.search(r'.{0,60}\bno new (entry|fact).{0,200}',r[3],re.I); print('  ',r[0],r[1],'|',m.group(0))
print('echo the word:',len(echo))
for r in echo[:14]:
    m=re.search(r'.{0,60}\bearns?\b.{0,90}',r[3],re.I); print('  ',r[0],r[1],'|',m.group(0))
