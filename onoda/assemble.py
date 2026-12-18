"""Join kit parts + Onoda world/scene into build/build_onoda_<tag>.py"""
import sys, ast
K = '/home/claude/kit/'; O = '/home/claude/oil/'; H = '/home/user/rick/onoda/'; tag = sys.argv[1]
tail = open(K + 'part_tail.py').read().replace('f"tower_{TAG}.blend"', 'f"onoda_{TAG}.blend"')
i = tail.index('        for s in (int(x) for x in ARG.split(",")):'); j = tail.index("except Exception:", i)
tail = tail[:i] + '''        for chunk in ARG.split(","):
            a, b = (int(x) for x in chunk.split("-"))
            sc.frame_start, sc.frame_end = G(1, a), G(1, b)
            sc.render.filepath = os.path.join(OUT, f"ch{a:04d}_{TAG}_")
            bpy.ops.render.render(animation=True); log("chunk done", a, b)
            open(os.path.join(OUT, f"ch{a:04d}_{TAG}.done"), "w").write("ok")
''' + tail[j:]
head = open(K + 'part_head.py').read().replace('LEN = {1: 94, 2: 89, 3: 99, 4: 91, 5: 96, 6: 96, 7: 55, 8: 97, 9: 144, 10: 58, 11: 145, 12: 105}', 'LEN = {1: 2460}')
parts = [O + 'w_mats_sky.py', O + 'w_builders.py', O + 'w_barrel.py', O + 'w_lantern.py', H + 'l_onoda.py', K + 'part_camcard.py',
         H + 'c_onoda.py', O + 'c_fx.py', O + 'c_look.py', H + 'w_onoda.py', H + 's_onoda.py']
mid = ''.join(open(p).read() + '\n' for p in parts)
mid_ind = '\n'.join(('    ' + l if l.strip() else l) for l in mid.split('\n'))
src = head + '\ntry:\n' + mid_ind + '\nexcept Exception:\n    log(traceback.format_exc()); raise\n' + tail
ast.parse(src); open(H + f'build/build_onoda_{tag}.py', 'w').write(src); print(len(src))
