"""sampler.py <out.tsv> <stop file>: every 0.5 s the memory of all the shell's commands without the page cache
(cgroup v1, total_rss), the one-minute load, the runnable tasks, the machine's busy and stolen jiffies, the number of
JVMs under this folder and of others, their resident memory, and the largest one. Others are named in <out.tsv>.others."""
import os, sys, time, glob
out, stop = sys.argv[1:]
CG = glob.glob('/sys/fs/cgroup/memory/process_api/*/claude-code-bash')[0]
MINE = '/scratchpad/queues/'
others = {}
with open(out, 'w') as f:
    f.write('time\trss_mib\tload1\trunnable\tbusy\tsteal\ttotal\tmine\tothers\tmine_rss_mib\tmax_jvm_mib\n')
    while not os.path.exists(stop):
        t = time.time()
        st = dict(l.split() for l in open(CG + '/memory.stat'))
        la = open('/proc/loadavg').read().split()
        c = list(map(int, open('/proc/stat').readline().split()[1:]))
        mine = oth = 0; rss = big = 0
        for p in os.listdir('/proc'):
            if not p.isdigit(): continue
            try:
                a = open('/proc/%s/cmdline' % p, 'rb').read().split(b'\0')
                if not a or not a[0].endswith(b'java'): continue
                r = int(open('/proc/%s/statm' % p).read().split()[1]) * 4096
                line = b' '.join(a).decode(errors='replace')
            except OSError:
                continue
            if MINE in line:
                mine += 1; rss += r; big = max(big, r)
            else:
                oth += 1
                if p not in others:
                    others[p] = 1
                    open(out + '.others', 'a').write('%s\t%s\t%s\n' % (time.strftime('%T'), p, line[:400]))
        busy = c[0]+c[1]+c[2]+c[5]+c[6]
        f.write('%.2f\t%d\t%s\t%s\t%d\t%d\t%d\t%d\t%d\t%d\t%d\n' % (t, int(st['total_rss'])>>20, la[0], la[3].split('/')[0], busy, c[7], sum(c[:8]), mine, oth, rss>>20, big>>20))
        f.flush()
        time.sleep(max(0, 0.5 - (time.time() - t)))
