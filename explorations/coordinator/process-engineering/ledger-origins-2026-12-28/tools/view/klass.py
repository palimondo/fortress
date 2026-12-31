"""The classes made by hand, row by row, from the claim and the judge's `seen`. ESC: bugs of ours that nobody knew at the landing of the rung that wrote them."""
from base import *
O=pickle.load(open(HERE+'/orig.pkl','rb'))
O[431]=('early','batch 6 F',0); O[693]=('13','W',0); O[1214]=('13','W',0); O[779]=('18','W',1); O[1369]=('39b','S',1); O[1456]=('40b','N',0); O[1647]=('42d','W4',0); O[1727]=('44b','W',1); O[716]=('15','B',1); O[645]=('11','W',1)
TO_ESC=[663,1148,1152,1314,1430,1449,1451,1558,1582,1591,1643,1732]   # judge: found; but a later batch found it
TO_FOUND=[999,1228,1302]                                           # judge: own-test; but the rung that wrote it filed it
FOUND=[n for n in O if (V[n].get('check')=='found' and n not in TO_ESC) or n in TO_FOUND]
NONE=[n for n in O if V[n].get('check')=='none']
ESC=[n for n in O if n not in FOUND and n not in NONE]
# the form that the rung's tests lacked. tuple: a tuple or pair, nested ones too; varargs; where: a where clause, its variables and size conditions, opened types; place: the place of a value or a type (block, if, typecase, label,
# return, field, assignment, array element, operand, function expression, variable); decl: the kind of declaration (generic, dotted, functional, inherited, overridden, of another component or api, unwritten type, no parameter, one more comprises level);
# arg: the kind of static argument or bound (function type, self-naming bound, computed size, one argument twice, trait above); own: a program's own type; refuse: a program to be refused, never tried;
# range: a value out of the range; old: ran before, and no form of these; time: threads, atomic, order of runs; other
C=dict(old=[517,533,747,944,1000,1654,1702], refuse=[691,1268,1582], range=[700,1343,1152,1451,1566,1628,1854], time=[979,1403,1533], other=[776,882,1130,1340,1346,1700,1148,1591,877,778],
 varargs=[1320,1505,1506,1507,1509,1510,1581,1669,1672,1726,1764,1792,1810],
 tuple=[1030,1048,1258,1315,1334,1345,1412,1670,1705,1558,1714,1770,1771,1776,1781,1801,1840,663],
 where=[1314,1394,1395,1430,1587,1588,1689,1732,1743,1752,1753,1755,1756,1757,1821,1825,1851,1852],
 place=[946,1008,1060,1176,1317,1318,1324,1370,1375,1381,1384,1396,1406,1443,1449,1452,1453,1699,1737,1769,1843],
 decl=[728,936,1271,1290,1362,1364,1407,1482,1574,1598,1643,1646,1648,1655,1658,1663,1666,1682,1760,1817],
 arg=[714,751,1083,1277,1432,1454,1754,1767], own=[1356,1624,1625,1627])
CL={n:k for k,v in C.items() for n in v}
FORMS=('varargs','tuple','where','place','decl','arg','own')
wt=lambda n: 1 if n in opens else 903/200
def third(b): return 'early' if b in('early','?') else ('11-26','27-37b','38-46')[0 if B.index(b)<=B.index('26') else 1 if B.index(b)<=B.index('37b') else 2]
if __name__=='__main__':
    dup=[n for k,v in C.items() for n in v]; print('dups',[n for n,c in collections.Counter(dup).items() if c>1]); 
    print('escaped',len(ESC),'found',len(FOUND),'none',len(NONE)); print('unclassed',[n for n in ESC if n not in CL],'not escaped but classed',[n for n in CL if n not in ESC])
    for lab,X in (('escaped',ESC),('known at the landing',FOUND),('none',NONE)):
        print(lab,'open',sum(n in opens for n in X),'closed judged',sum(n not in opens for n in X),'weighted',round(sum(map(wt,X))), collections.Counter(third(O[n][0]) for n in X), {k:round(sum(wt(n) for n in X if third(O[n][0])==k)) for k in ('early','11-26','27-37b','38-46')})
    print({k:(len([n for n in ESC if CL.get(n)==k]),len([n for n in ESC if CL.get(n)==k and n in opens]),round(sum(wt(n) for n in ESC if CL.get(n)==k))) for k in C})
    F=[n for n in ESC if CL.get(n) in FORMS]; print('forms',len(F),'open',sum(n in opens for n in F),'weighted',round(sum(map(wt,F))))
    print('early by class',collections.Counter(CL.get(n) for n in ESC if third(O[n][0])=='early'))
    print('found because',collections.Counter((V[n].get('open_because'),) for n in FOUND if n in opens), collections.Counter(who.get(n) for n in FOUND))
