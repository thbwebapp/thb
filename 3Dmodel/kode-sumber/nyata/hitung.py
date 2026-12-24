"""hitung.py id - segitiga per bagian (urut besar) tanpa membangun GLB."""
import sys, re
s = open('model/%s.py' % sys.argv[1]).read().replace("sys.path.insert(0, '..'); sys.path.insert(0, '.')", "sys.path.insert(0, '/home/claude/kerja/nyata')"); i = s.index('h.rakit('); s = s[:i] + "\nL = [(len(b['j'].F), str(b['tulang'])[:26], tuple((b['j'].V.min(0)).round(2)), tuple((b['j'].V.max(0)).round(2))) for b in h.b.L] + [(len(j.F), 'BENING ' + str(j.tulang)[:20], tuple(j.V.min(0).round(2)), tuple(j.V.max(0).round(2))) for j in h.b.bening] + [(len(j.F), 'JALA', '', '') for j in h.jala]\nprint(sum(x[0] for x in L)); [print(*x) for x in sorted(L, key=lambda q: -q[0])[:%d]]" % int(sys.argv[2] if len(sys.argv) > 2 else 24)
exec(compile(s, sys.argv[1], 'exec'))
