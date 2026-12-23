#!/usr/bin/env python3
"""parts.py <scala_src folder> <out folder>: copies of the checker's sources in which clg.Probe charges the nodes and
the CPU time of a call's check to its parts, from the step that keeps the choices on; each part without those inside it.
For a scratch class folder, never the tree."""
import sys, os, re
src, out = sys.argv[1:3]
def P(name, body): return '_root_.clg.Probe.in("%s", () => %s)' % (name, body)
def patch(rel, puts, defs=()):
    s = open(os.path.join(src, rel)).read()
    for old, new in puts:
        assert s.count(old) >= 1, old
        s = s.replace(old, new)
    # a method whose whole body is one part: its text is renamed, and a method of the old name calls it
    for name, call, part in defs:
        m = re.search(r'\n( *)((?:private |protected |override )*)def %s\b' % name, s)
        i = m.start() + 1; j = s.index('= {\n', i) if '= {\n' in s[i:i+1500] else None
        head = s[i:j]
        s = s[:i] + head + '= ' + P(part, call) + '\n' + head.replace('def ' + name, 'def ' + name + 'Part').replace('override ', '') + s[j:]
    open(os.path.join(out, os.path.basename(rel)), 'w').write(s)
patch('typechecker/impls/Functionals.scala', [
    ('try { quiet.choice(question, iargs) } finally', 'try { ' + P('1 a choice made', 'quiet.choice(question, iargs)') + ' } finally'),
    ('given.at(question, getStaticArgsFromApp(errorFactory.app).getOrElse(Nil))', P('2 a choice given again', 'given.at(question, getStaticArgsFromApp(errorFactory.app).getOrElse(Nil))')),
    ('KeptChoice.shapeOf(question, shapeOf) match', P('3 the shape of a question', 'KeptChoice.shapeOf(question, shapeOf)') + ' match'),
    ('checkExpr(op).asInstanceOf[FunctionalRef]\n', P('5 an operator\'s reference', 'checkExpr(op)') + '.asInstanceOf[FunctionalRef]\n'),
    ('val checkedFn = checkExpr(fn)', 'val checkedFn = ' + P('5 a function\'s reference', 'checkExpr(fn)')),
], [('checkApplicableWithoutInference', 'checkApplicableWithoutInferencePart(arrow, preCandidate, args)', '1a a declaration without static parameters'),
    ('checkApplicableWithInference', 'checkApplicableWithInferencePart(arrow, preCandidate, context, args0)', '1b a generic declaration, by subtyping'),
    ('checkApplicableWithCoercion', 'checkApplicableWithCoercionPart(arrow, preCandidate, context, args, promote)', '1c a generic declaration, with coercion'),
    ('preDefault', 'preDefaultPart(arrow, context, args)', '1d a numeral\'s default before inference'),
    ('numeralMeeting', 'numeralMeetingPart(leaves, more)', '1e where numerals meet'),
])
patch('typechecker/STypeChecker.scala', [], [('placedAt', 'placedAtPart(e, p)', '1f a constant placed')])
patch('typechecker/CoercionOracle.scala', [
    ('inferStaticParams(a, t, None).isDefined)', P('1n an inference, for the targets of a type', 'inferStaticParams(a, t, None).isDefined') + ')'),
    ('        inferStaticParams(liftedCoercion._2, t, None).filter', '        ' + P('1o an inference, for a coercion', 'inferStaticParams(liftedCoercion._2, t, None)') + '.filter'),
], [('coercionFunction', 'coercionFunctionPart(t, u, maybeArg, onTie)', '1g the function of a coercion'),
    ('moreSpecificDeclared', 'moreSpecificDeclaredPart(f, g)', '1i two declarations ranked')])
patch('useful/STypesUtil.scala', [
    ('        def filtered = addOverloadings(', '        def filtered = _root_.clg.Probe.in("4 an applicand made", () => filtered1)\n        def filtered1 = addOverloadings('),
], [('inferLiftedStaticParams', 'inferLiftedStaticParamsPart(fnType, argType, mOps)', '1h the receiver\'s static arguments')])
patch('typechecker/DeclarationChoice.scala', [], [('besideValues', 'besideValuesPart(args)', '1k values beside numerals'),
    ('numeralAttempt', 'numeralAttemptPart', '1l the numerals\' own attempt'), ('among', 'amongPart(es)', '1m the choice among candidates')])
