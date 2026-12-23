"""Leva as poses-chave para o jogo (js/poses.js), guardando só o que muda em relação à guarda de cada um."""
import json, sys, poses
R = lambda v: [round(float(x), 2) for x in v] if isinstance(v, (tuple, list)) else round(float(v), 2) if isinstance(v, (int, float)) else v
S = {}
for n in ('rin', 'dandara', 'touro', 'cha', 'faisca', 'ninguem'):
    A = poses.anims(n); g = {k: R(v) for k, v in A['parado'][0].items() if k != 'vento'}; S[n] = {'g': g}
    for a, L in A.items():
        if a in ('parado', 'anda'): continue
        S[n][a] = [{k: R(v) for k, v in q.items() if k != 'vento' and R(v) != g.get(k)} for q in L]
open(sys.argv[1], 'w').write('// Poses-chave de cada lutador (feito por atelie/exporta_poses.py).\nconst POSES = ' + json.dumps(S, separators=(',', ':')).replace('"', "'").replace("'", '"') + ';\n')
