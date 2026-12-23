# A change that is finished as a patch

A probe has worked this change out, built it and run it. Your section names its patches and its report. You bring it onto the batch's code and show that it does there what the probe saw. You do not design it again.

1. **The test first.** Apply the part of the patch that holds the tests, and nothing else. Run them through the harness on the code as it stands, and see them fail as the probe's report says. In that command echo a line `Expected failure: ...` before the run. A patch without a test for its goal gets one from you here.
2. **The patch.** Apply the rest with `git apply --index`, in the order that your section gives, a commit for each part. If a hunk does not fit, bring it onto the new code by its sense and say so in your report. If the change itself no longer holds, stop there and say why.
3. **Build once,** and see the tests pass.
4. **Only the checks that the probe did not run,** as your section names them, and the tests that meet another change on which this code now stands.
5. **The report:** the patches as applied and what differs from the files, the failing and the passing run, and your checks. Quote the probe's report for the rest. The lines for the record are often in the probe's folder: put them into `record.md`, corrected to what landed.

Run nothing that the probe ran: no suite, no count, no comparison of class files, no second look at the old code. If a test needs the one library compiled on the old code, and the base build does not hold it, quote the probe's failing run instead of compiling it. Such repeats were most of the time that rungs of this kind took, and they found nothing.
