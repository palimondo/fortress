# for each team method gone between the base and the combined tree: which commit took it out (first-parent list), the pieces apart from batch 45's rungs
import subprocess,re
names="SignatureAndConverter descToType fortressConverter emptyConverter initializeEntry initializeTables strip toImplFFFF testForeign fortressTypeForForeignJavaType jvmTypeExtendsAny actuallyOverloaded addErrors addExtraKeys asm_loadop boundPattern canonicalizeStaticParameters chooseName closureClassNameForGenericOverloadArm compute_overload_name conditionallyCastParameter dumpMethodChaining dumpOverloadedMethodChaining dumpTraitMethodSigs enQuote equalLValue equalListLValues evalArg evaluateSubExprsAppropriately extractStringParameters forDoParallel forExprsParallel forExprsSerial forFunctionalRef functionName functionTemplateName functionTemplateNameDetailed genParallelExprs generateForwardingFor generateTaskCompute genericMethodClosureName genericTemplateName infiniteLoop instanceArrowSchema isExpandedAngle isExpandedOx mangleOrNotFortressFileName matchingCount maybeChunk maybeVarInTypeDesc nonCollidingClosureName nonCollidingSingleName nonVar oMangle outFinder partitionByMethodArgCount pushParamsNotSelf resolveMethodAndSignature stringListToGenericOfObjects templateClosingRightOxford".split()
def run(a): return subprocess.run(a,capture_output=True,text=True).stdout
pieces={'0ac013841c':'entry','3995575f95':'tree-check','efa1d03e36':'native-node','f186e6da3a':'class-plan-switch','25f4d5a53c':'one-evaluator','7951b29f66':'class-check-gate','1cc16c26d2':'runtime-alone','fc96368f8e':'all-errors','6bd702aab7':'facts-fields','58288664f0':'place-and-form'}
import collections
g=collections.defaultdict(list)
def cnt(c,n): 
    s=run(['git','grep','-hw',n,c,'--','ProjectFortress/src'])
    return len(re.findall(r'\b%s\b'%n,s))
order=['8832543ed7','0ac013841c','3995575f95','efa1d03e36','f186e6da3a','25f4d5a53c','7951b29f66','1cc16c26d2','fc96368f8e','6bd702aab7','58288664f0']
for n in names:
    # definition present?
    pat=r'(def\s+|class\s+|[\w>\]]\s+)%s\s*(\(|\{|extends|$)'%n
    prev=None
    for c in order:
        s=run(['git','grep','-hw',n,c,'--','ProjectFortress/src'])
        s='\n'.join(l for l in s.split('\n') if not l.strip().startswith(('//','*')))
        d=len(re.findall(r'(?:def\s+|class\s+|(?:private|public|protected|static|final)\s[^=;(]*\s)%s\b'%n,s))
        if d==0:
            g['on main with batch 45 run 1' if c==order[0] else pieces[c]].append(n); break
    else: g['still'].append(n)
for k in g: print(k,len(g[k]),' '.join(g[k]))
