"""Arenas em 3D feitas por código. Câmera frontal; o chão da luta fica perto da borda de baixo."""
import sys, os, math, random, bpy, addon_utils; from mathutils import Vector
addon_utils.enable('cycles'); bpy.ops.wm.read_factory_settings(use_empty=True); n = sys.argv[1]; out = sys.argv[2]; esc = float(sys.argv[3]) if len(sys.argv) > 3 else 1; random.seed(hash(n) % 1 + len(n) * 7); R = random.uniform; S = bpy.context.scene
rgb = lambda h: tuple((int(h[i:i + 2], 16) / 255) ** 2.2 for i in (1, 3, 5)) + (1,); _m = {}
def mat(c, rug=.7, em=0, metal=0, tex=None, c2=None, e=1.0, alfa=1):
    k = (c, rug, em, metal, tex, c2, e, alfa)
    if k in _m: return _m[k]
    m = bpy.data.materials.new('m'); m.use_nodes = True; N = m.node_tree.nodes; L = m.node_tree.links; b = N['Principled BSDF']; b.inputs['Base Color'].default_value = rgb(c); b.inputs['Roughness'].default_value = rug; b.inputs['Metallic'].default_value = metal; b.inputs['Alpha'].default_value = alfa
    if em: b.inputs['Emission Color'].default_value = rgb(c); b.inputs['Emission Strength'].default_value = em
    if tex:
        tc = N.new('ShaderNodeTexCoord'); mp = N.new('ShaderNodeMapping'); L.new(tc.outputs['Object'], mp.inputs[0]); mp.inputs['Scale'].default_value = (e, e, e)
        if tex == 'tijolo': t = N.new('ShaderNodeTexBrick'); t.inputs['Color1'].default_value = rgb(c); t.inputs['Color2'].default_value = rgb(c2 or c); t.inputs['Mortar'].default_value = tuple(x * .3 for x in rgb(c)[:3]) + (1,); L.new(mp.outputs[0], t.inputs['Vector']); cor = t.outputs['Color']; f = t.outputs['Fac']
        else:
            t = N.new('ShaderNodeTexNoise') if tex != 'onda' else N.new('ShaderNodeTexWave'); t.inputs['Scale'].default_value = 2; t.inputs['Detail'].default_value = 8
            if tex == 'onda': t.inputs['Distortion'].default_value = 5; mp.inputs['Scale'].default_value = (e, e * .25, e * .25)
            L.new(mp.outputs[0], t.inputs['Vector']); r = N.new('ShaderNodeValToRGB'); q = r.color_ramp.elements; q[0].position = .32; q[1].position = .68; q[0].color = rgb(c); q[1].color = rgb(c2 or c); f = t.outputs['Fac']; L.new(f, r.inputs[0]); cor = r.outputs[0]
        L.new(cor, b.inputs['Base Color']); bp = N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = .5; bp.inputs['Distance'].default_value = .15; L.new(f, bp.inputs['Height']); L.new(bp.outputs[0], b.inputs['Normal'])
        if em: L.new(cor, b.inputs['Emission Color'])
    _m[k] = m; return m
_me = {}
def forma(k, f):
    if k not in _me:
        V, F = f(); me = bpy.data.meshes.new('f'); me.from_pydata(V, [], F); me.materials.append(None); _me[k] = me
    return _me[k]
def poe(me, x, y, z, e, m, r=(0, 0, 0), suave=0):
    if suave and not me.polygons[0].use_smooth: me.polygons.foreach_set('use_smooth', [True] * len(me.polygons))
    o = bpy.data.objects.new('o', me); o.location = (x, y, z); o.scale = e; o.rotation_euler = r; S.collection.objects.link(o); o.material_slots[0].link = 'OBJECT'; o.material_slots[0].material = m; return o
def fcubo(a, b, c, q):  # caixa com cantos chanfrados
    def f():
        V = []; F = []
        for i, (z, k) in enumerate(((-c / 2, q), (-c / 2 + q, 0), (c / 2 - q, 0), (c / 2, q))): X = a / 2 - k; Y = b / 2 - k; V += [(-X + q, -Y, z), (X - q, -Y, z), (X, -Y + q, z), (X, Y - q, z), (X - q, Y, z), (-X + q, Y, z), (-X, Y - q, z), (-X, -Y + q, z)]
        for i in range(3): F += [(i * 8 + j, i * 8 + (j + 1) % 8, i * 8 + 8 + (j + 1) % 8, i * 8 + 8 + j) for j in range(8)]
        return V, F + [tuple(range(7, -1, -1)), tuple(range(24, 32))]
    return f
CUBO = lambda: ([(x, y, z) for z in (-.5, .5) for x, y in ((-.5, -.5), (.5, -.5), (.5, .5), (-.5, .5))], [(3, 2, 1, 0), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)])
def cx(x, y, z, a, b, c, m, bev=.06, r=(0, 0, 0)):
    if bev and min(a, b, c) > bev * 2.5: return poe(forma((round(a, 2), round(b, 2), round(c, 2), bev), fcubo(a, b, c, bev)), x, y, z + c / 2, (1, 1, 1), m, r)
    return poe(forma('cubo', CUBO), x, y, z + c / 2, (a, b, c), m, r)
def cil(x, y, z, r, h, m, r2=None, v=20, rot=(0, 0, 0)):
    k = 1 if r2 is None else round(r2 / r, 2)
    def f(): V = [(math.cos(i / v * 6.28319) * q, math.sin(i / v * 6.28319) * q, w) for q, w in ((1, -.5), (k, .5)) for i in range(v)]; return V, [(i, (i + 1) % v, v + (i + 1) % v, v + i) for i in range(v)] + [tuple(range(v - 1, -1, -1)), tuple(range(v, 2 * v))]
    me = forma(('c', k, v), f)
    if not me.polygons[0].use_smooth: me.polygons.foreach_set('use_smooth', [True] * v + [False, False])
    return poe(me, x, y, z + h / 2, (r, r, h), m, rot)
def fesf(U, W):
    def f(): V = [(math.sin(a / W * math.pi) * math.cos(b / U * 6.28319), math.sin(a / W * math.pi) * math.sin(b / U * 6.28319), math.cos(a / W * math.pi)) for a in range(W + 1) for b in range(U)]; return V, [((a - 1) * U + b, a * U + b, a * U + (b + 1) % U, (a - 1) * U + (b + 1) % U) for a in range(1, W + 1) for b in range(U)]
    return f
def esf(x, y, z, r, m, e=(1, 1, 1), ico=0): q = {0: (24, 14), 1: (6, 4), 2: (9, 6)}[ico]; return poe(forma(('e', ico), fesf(*q)), x, y, z, (r * e[0], r * e[1], r * e[2]), m, (R(0, 3), R(0, 3), R(0, 3)) if ico else (0, 0, 0), suave=not ico)
def rosca(x, y, z, r, t, m):
    def f(): U = 28; W = 8; return [((1 + t / r * math.cos(b / W * 6.28319)) * math.cos(a / U * 6.28319), (1 + t / r * math.cos(b / W * 6.28319)) * math.sin(a / U * 6.28319), t / r * math.sin(b / W * 6.28319)) for a in range(U) for b in range(W)], [(a * W + b, (a + 1) % U * W + b, (a + 1) % U * W + (b + 1) % W, a * W + (b + 1) % W) for a in range(U) for b in range(W)]
    return poe(forma(('t', round(t / r, 2)), f), x, y, z, (r, r, r), m, suave=1)
def luz(x, y, z, e, c, t=2, tipo='POINT', alvo=None):
    l = bpy.data.lights.new('l', tipo); l.energy = e; l.color = rgb(c)[:3]; o = bpy.data.objects.new('l', l); o.location = (x, y, z); S.collection.objects.link(o)
    if tipo == 'AREA': l.size = t
    elif tipo == 'POINT': l.shadow_soft_size = t
    else: l.angle = .05
    if alvo: o.rotation_euler = (Vector(alvo) - Vector((x, y, z))).to_track_quat('-Z', 'Y').to_euler()
def ceu(cs, forca=1):  # degradê vertical
    w = bpy.data.worlds.new('w'); S.world = w; w.use_nodes = True; N = w.node_tree.nodes; L = w.node_tree.links; tc = N.new('ShaderNodeTexCoord'); sx = N.new('ShaderNodeSeparateXYZ'); L.new(tc.outputs['Generated'], sx.inputs[0]); r = N.new('ShaderNodeValToRGB'); q = r.color_ramp.elements
    while len(q) < len(cs): q.new(.5)
    for e, (p, c) in zip(q, cs): e.position = p; e.color = rgb(c)
    ns = N.new('ShaderNodeTexNoise'); ns.inputs['Scale'].default_value = 3.2; ns.inputs['Detail'].default_value = 9; mp = N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1, 1, 5); L.new(tc.outputs['Generated'], mp.inputs[0]); L.new(mp.outputs[0], ns.inputs['Vector']); mr = N.new('ShaderNodeMath'); mr.operation = 'MULTIPLY_ADD'; mr.inputs[1].default_value = .16; L.new(ns.outputs['Fac'], mr.inputs[0]); mz = N.new('ShaderNodeMath'); mz.operation = 'MULTIPLY_ADD'; mz.inputs[1].default_value = 1.25; mz.inputs[2].default_value = .4; L.new(sx.outputs[2], mz.inputs[0]); L.new(mz.outputs[0], mr.inputs[2]); L.new(mr.outputs[0], r.inputs[0]); b = N['Background']; L.new(r.outputs[0], b.inputs[0]); b.inputs[1].default_value = forca
def folhas(V, F, m, suave=0):
    me = bpy.data.meshes.new('fo'); me.from_pydata(V, [], F); me.materials.append(m); o = bpy.data.objects.new('fo', me); S.collection.objects.link(o); return o
def copa(x, y, z, r, cs, k=16):  # nuvem de pétalas
    bl = [(x + R(-r, r), y + R(-r, r) * .6, z + R(-r, r) * .5, r * R(.28, .55)) for _ in range(k)]
    for c in cs:
        V = []; F = []
        for _ in range(2600):
            X, Y, Z, q = random.choice(bl); d = Vector((R(-1, 1), R(-1, 1), R(-1, 1))).normalized() * q * R(.82, 1.08); p = Vector((X, Y, Z)) + d; u = d.cross(Vector((R(-1, 1), R(-1, 1), R(-1, 1)))).normalized() * R(.09, .17); v = (d.normalized() + Vector((R(-.7, .7), R(-.7, .7), R(-.7, .7)))).cross(u).normalized() * R(.09, .17); i = len(V); V += [p - u, p - v, p + u, p + v]; F.append((i, i + 1, i + 2, i + 3))
        folhas(V, F, mat(c, .8))
    for X, Y, Z, q in bl: esf(X, Y, Z, q * .84, mat(cs[2], .9), ico=2)
def palmeira(X, Y, Z, n=13):
    for k in range(n):
        a = k / n * 6.283 + R(-.2, .2); L = R(3.4, 4.6); ca = R(.5, 1.5); V = []; F = []
        for j in range(26):
            t = j / 25; ex = lambda t: Vector((X + math.cos(a) * t * L * .95, Y + math.sin(a) * t * L * .8, Z + math.sin(t * 2.0) * ca - t * t * 2.3)); p = ex(t); q = ex(t + .03); lado = (q - p).cross(Vector((0, 0, 1))).normalized(); w = math.sin(min(1, t * 1.15 + .12) * 2.9) * .85
            for sg in (-1, 1): i = len(V); pt = p + lado * sg * w + Vector((0, 0, -w * .55)) + (q - p) * 3; V += [p, q, pt]; F.append((i, i + 1, i + 2))
        folhas(V, F, mat(random.choice(['#2c8c3c', '#48b040', '#1c6c30', '#68b848']), .55))
def gente(y, z, cores, passo=1.15, x0=-32, x1=32, longe=0):
    x = x0
    while x < x1:
        c = mat(random.choice(cores)); p = mat(random.choice(['#e0a47c', '#8c5434', '#5c3424', '#f0c4a0', '#b87850'])); hb = mat(random.choice(['#20140f', '#3c2418', '#141420', '#7c4a20'])); h = R(.9, 1.12); X = x + R(-.2, .2); cal = mat(random.choice(['#f4f4f0', '#30384c', '#e8e0d0', '#404040'])); v = 8 if longe else 14
        if not longe:
            for sg in (-1, 1): cil(X + sg * .17 * h, y, z, .15 * h, 1.45 * h, cal, .19 * h, v); esf(X + sg * .17 * h, y - .12, z + .08, .17, p, (.8, 1.5, .6))
        cil(X, y, z + 1.3 * h, .3 * h, 1.05 * h, c, .4 * h, v).scale.y *= .7; esf(X, y, z + 2.33 * h, .4 * h, c, (1, .7, .42)); cil(X, y, z + 2.4 * h, .11 * h, .3, p, v=v); esf(X, y, z + 2.86 * h, .27 * h, p, (.88, .95, 1.12)); esf(X, y + .07, z + 2.98 * h, .3 * h, hb, (.95, .95, .95))
        g_ = R(0, 1)
        for sg in (-1, 1):
            o = Vector((X + sg * .42 * h, y, z + 2.32 * h)); m1 = o + (Vector((sg * .35, -.1, .62)) if g_ < .35 else Vector((sg * .22, -.2, -.62))) * h; m2 = m1 + (Vector((-sg * .1, -.05, .62)) if g_ < .35 else Vector((-sg * .42, -.4, .28)) if g_ < .8 else Vector((0, -.1, -.55))) * h
            for q, w, mt, t in ((o, m1, c, .115), (m1, m2, p, .09)): d = w - q; k = cil(0, 0, 0, t * h, d.length, mt, v=v); k.location = (q + w) / 2; k.rotation_euler = d.to_track_quat('Z', 'Y').to_euler()
            esf(*m2, .11 * h, p)
        x += passo * R(.85, 1.2)
# unidades: 1 = 1 dm*... aqui 1 unidade = 40 cm; o lutador tem ~4,2 de altura
if n == 'telhado':
    ceu([(.42, '#ffb060'), (.52, '#f06a58'), (.62, '#a03c78'), (.8, '#3c2468'), (1, '#1c1444')], .9); cx(0, 6, -1, 90, 34, 1, mat('#5c5664', .55, tex='r', c2='#777084', e=.6)); cx(0, 13, 0, 90, .8, 1.0, mat('#7c6c74', .8, tex='r', c2='#94848c'))
    for i in range(-24, 25): cil(i * 1.9, 13, 1, .06, 2.4, mat('#30283c', .4, metal=.8), v=8)
    for z in (1.9, 3.3): cx(0, 13, z, 90, .09, .09, mat('#30283c', .4, metal=.8), 0)
    for i in range(70): y = R(30, 95); h = R(2, 12) + (y - 30) * .12; w = R(3.5, 7); x = R(-75, 75); cx(x, y, -14, w, w, 14 + h, mat(random.choice(['#38284c', '#4a3058', '#2c2444', '#5c3c5c']), .8), 0); [cx(x - w / 2 + .5 + a * .9, y - w / 2 - .03, b * 1.25 - 4, .45, .05, .7, mat(random.choice(['#ffd890', '#ffb860', '#fff0c0']), em=3.2), 0) for a in range(int(w / .9)) for b in range(int((h + 3) / 1.25)) if random.random() < .36]
    cx(-15, 9, 0, 7, 5, 5, mat('#84586a', .8, tex='tijolo', c2='#9c6c78', e=.8)); cx(-15, 6.45, 0, 2, .15, 3.6, mat('#2c5c74', .5)); cil(15, 9.5, 2.4, 2.4, 3.8, mat('#8c5c44', .7, tex='onda', c2='#a87454', e=2)); cil(15, 9.5, 6.2, 2.7, 1.5, mat('#4c3440'), .1); [cil(15 + a, 9.5 + b, 0, .16, 2.4, mat('#30283c')) for a in (-1.6, 1.6) for b in (-1.6, 1.6)]
    cx(6.5, 12.2, 5.4, 8, .3, 2.6, mat('#241834', .4)); [cx(3.4 + i * 1.25, 12.0, 6.1 + (i % 2) * .15, .8, .12, 1.2, mat(['#ff4878', '#40e0ff', '#ffd040'][i % 3], em=9), .1) for i in range(6)]; [cil(6.5 + a, 12.2, 0, .12, 5.5, mat('#241834')) for a in (-3, 3)]
    [cx(R(-6, 2), 11.6, 0, 1.3, 1, R(.8, 1.3), mat('#a0a0ac', .4, metal=.5)) for _ in range(3)]; luz(6, 10, 7, 900, '#ff70a0'); luz(-10, 4, 6, 500, '#ffb070'); luz(30, 60, 14, 5, '#ffb070', tipo='SUN', alvo=(0, 0, 0)); luz(-10, -14, 18, 5200, '#ffc0b0', 14, 'AREA', (0, 6, 0)); luz(0, 12, 26, 9000, '#ff9060', 22, 'AREA', (0, 45, 4))
if n == 'roda':
    ceu([(.42, '#ffe0a8'), (.52, '#a8dcf0'), (.7, '#48a0e0'), (1, '#2060b0')], 1.1); cx(0, 6, -1, 90, 40, 1, mat('#ecc890', .95, tex='r', c2='#d8a868', e=.7)); cx(0, 50, -1.2, 200, 60, 1, mat('#1c90b0', .08, tex='r', c2='#40c0d0', e=.8))
    [cx(0, 20 + i * 3.4, -.25, 200, .35, .12, mat('#ffffff', .6, em=.4), 0) for i in range(3)]; [esf(x, 95, -3, r, mat('#3c7c68', .95, tex='r', c2='#5c9c70', e=.5), (1.5, .6, 1)) for x, r in ((-48, 18), (-20, 11), (40, 22), (72, 14))]
    for x, h in ((-14, 9), (-19, 11), (17, 10.5), (12.6, 8)):
        for i in range(14): cil(x + math.sin(i / 13 * 1.4) * 1.6 * (1 if x < 0 else -1), 12, h * i / 14, .36 - i * .008, h / 14 + .1, mat('#8c6440', .9, tex='onda', c2='#6c4828', e=3), v=12)
        X = x + math.sin(1.4) * 1.6 * (1 if x < 0 else -1)
        palmeira(X, 12, h + .3)
        [esf(X + R(-.5, .5), 11.6, h - .1, .34, mat('#6c4420', .6)) for _ in range(4)]
    gente(10.4, 0, ['#ffffff', '#f4f0e0', '#fff8f0', '#f0c030', '#28a060'], 1.3, -11, 11); cx(-7, 8.8, 0, .1, .1, 3.8, mat('#6c4020'), 0, (0, .18, 0)); esf(-7.2, 8.6, 1.4, .42, mat('#c87830', .5)); cil(-5, 8.8, 0, .55, 2.2, mat('#b06030', .6, tex='onda', c2='#8c4420', e=2), .45); cil(-5, 8.8, 2.2, .5, .1, mat('#f8ecd0'))
    for s, X in ((1, 9.5), (-1, -9.8)): cil(X, 14, 0, .08, 6, mat('#f0f0f0')); [cx(X + s * (.45 + i * .8), 14, 5.2 - i * .02 + math.sin(i * 1.2) * .1, .82, .06, 1.1, mat(['#f0b820', '#20a058'][i % 2]), 0) for i in range(4)]
    luz(-30, -30, 50, 4.2, '#fff0d0', tipo='SUN', alvo=(0, 0, 0))
if n == 'arena':
    ceu([(0, '#100820'), (1, '#1c1038')], .5); cx(0, 6, -1.2, 40, 26, 1.2, mat('#d8b060', .7, tex='r', c2='#c49848', e=1.2), .2); cx(0, 6, -3, 200, 90, 1, mat('#201830', .9))
    for X in (-14.5, 14.5): cil(X, 12, 0, .42, 5.2, mat('#c02c30', .4)); esf(X, 12, 5.4, .55, mat('#f0b830', .3, metal=.7)); cx(X, 11.5, 1.2, 1.3, .7, 3.4, mat('#f0f0f0' if X < 0 else '#208850', .5), .25)
    for z, c in ((1.5, '#f0f0f0'), (2.9, '#e03038'), (4.3, '#208850')): cil(0, 12, z, .11, 29, mat(c, .4), rot=(0, math.pi / 2, 0)).location.z = z
    for f in range(7): cx(0, 17 + f * 2.4, -2.6 + f * 1.35, 100, 2.4, 1.2, mat('#382848')); gente(16.8 + f * 2.4, -1.4 + f * 1.35, ['#e04050', '#f0b830', '#30a060', '#4070d0', '#e0e0e8', '#a050c0'], 1.5, -26, 26, 1)
    for i in range(13): x = -24 + i * 4; cx(x, 36, 13.5, 3, .1, 2.2, mat(['#f0b830', '#e03048', '#208850'][i % 3], em=.3), 0, (0, R(-.1, .1), 0))
    for i in range(9): x = -20 + i * 5; cil(x, 20, 15.2, .7, .8, mat('#fff4d0', em=22), .9); luz(x, 16, 15, 900, ['#fff0c0', '#ff90a0', '#a0ffc0'][i % 3])
    luz(0, -6, 16, 4200, '#fff0d8', 12, 'AREA', (0, 10, 0))
if n == 'jardim':
    ceu([(.42, '#f8d8c8'), (.55, '#e8a8b8'), (.75, '#8088c0'), (1, '#485898')], .9); cx(0, 6, -1, 90, 30, 1, mat('#b0a898', .7, tex='tijolo', c2='#98948c', e=.35)); esf(0, 90, -18, 40, mat('#8890b8', 1, tex='r', c2='#a8a8cc', e=.3), (1.6, .3, 1)); esf(-45, 80, -10, 26, mat('#707ca8', 1), (1.4, .3, 1)); esf(50, 75, -10, 24, mat('#7880ac', 1), (1.4, .3, 1)); V = mat('#b03028', .45); T = mat('#2c5058', .5, tex='onda', c2='#3c6870', e=4); O = mat('#e0a838', .3, metal=.7)
    for X in (-5.5, -1.9, 1.9, 5.5): cil(X, 14, .6, .34, 5, V); cil(X, 14, .4, .5, .4, mat('#d8d0c0'))
    cx(0, 15.5, 0, 14, 6, .6, mat('#c8bca8', .7)); cx(0, 17, .6, 11.4, .3, 4.8, mat('#f4e4c4', .8, em=.25)); [cx(-5 + i * 1.25, 16.8, .8, .1, .1, 4.4, mat('#5c2c20'), 0) for i in range(9)]; [cx(0, 16.8, 1.2 + i * 1.1, 11, .1, .08, mat('#5c2c20'), 0) for i in range(4)]
    for k, (w, z) in enumerate(((17, 5.6), (11.5, 8.4))):
        for i in range(8): cx(0, 15.5, z + i * .24, w - i * 1.15 * (1.15 if k else 1.3), 8 - i * .85, .26, T, .08)
        for s in (-1, 1): cx(s * (w / 2 + .1), 12, z + .25, .9, .5, .3, O, .1, (0, -s * .5, 0))
        if not k: cx(0, 15.5, 7.4, 9, 4, 1.4, V)
    for X in (-13, 13):
        for i in range(12): cil(X + math.sin(i * .5) * .4 * (1 if X < 0 else -1), 11, i * .5, .4 - i * .022, .6, mat('#54342c', .9, tex='onda', c2='#3c2420', e=3), v=10)
        copa(X, 11, 7.2, 3.3, ['#f8a8c0', '#ffc8d8', '#f080a8', '#ffe8f0'], 26)
    for X in (-8.4, 8.4): cil(X, 9.6, 0, .5, .4, mat('#a09888')); cil(X, 9.6, .4, .22, 1.5, mat('#a09888')); cx(X, 9.6, 1.9, 1.0, 1.0, .9, mat('#ffd080', em=5), .1); cil(X, 9.6, 2.8, 1.0, .6, mat('#888070'), .1, 4); luz(X, 8.6, 2.4, 260, '#ffc070', .5)
    for X in (-3.7, 0, 3.7): esf(X, 13.4, 4.6, .48, mat('#ff5038', em=3.5), (1, 1, 1.2)); cil(X, 13.4, 5.1, .02, .8, mat('#301010'))
    [esf(R(-18, 18), R(-2, 11), .03, R(.08, .15), mat('#ffb0c8', .8), (1, .7, .15)) for _ in range(160)]; luz(-25, -20, 30, 2.6, '#ffe0c8', tipo='SUN', alvo=(0, 0, 0)); luz(10, -14, 16, 3000, '#ffe0e8', 12, 'AREA', (0, 8, 2))
if n == 'usina':
    ceu([(.4, '#182040'), (.6, '#0c1428'), (1, '#060a18')], .8); cx(0, 6, -1, 90, 34, 1, mat('#3c4450', .35, tex='tijolo', c2='#485260', e=.3, metal=.3)); cx(0, 22, 0, 90, 1, 20, mat('#283040', .6, tex='tijolo', c2='#303a4c', e=.5)); Me = mat('#5c6878', .35, metal=.85); C = mat('#c87040', .3, metal=.9); Z = mat('#60e8ff', em=14)
    for X in (-13, -4.6, 4.6, 13):
        cil(X, 13, 0, 1.7, .8, Me); cil(X, 13, .8, .5, 5.2, Me)
        for i in range(11): rosca(X, 13, 1.1 + i * .42, 1.15 - i * .035, .16, C)
        esf(X, 13, 6.7, 1.0, Me, (1.2, 1.2, .8)); esf(X, 13, 7.6, .34, Z); luz(X, 11.4, 7.4, 700, '#60d8ff', .4)
    for a, b in ((-13, -4.6), (4.6, 13)):
        p = [(a + (b - a) * i / 12, 13, 7.6 + (R(-.7, .7) if 0 < i < 12 else 0)) for i in range(13)]
        for q, r in zip(p, p[1:]): v = Vector(r) - Vector(q); o = cil(0, 0, 0, .05, v.length, Z, v=6); o.location = (Vector(q) + Vector(r)) / 2; o.rotation_euler = v.to_track_quat('Z', 'Y').to_euler()
    for z in (9.6, 11): cil(0, 20, z, .45, 90, Me, rot=(0, math.pi / 2, 0)).location.z = z
    for i in range(11): x = -25 + i * 5; cx(x, 21.2, 2, 2.6, .4, 4, mat('#384454', .5, metal=.5)); [cx(x + a, 20.9, 3 + b * .8, .3, .1, .3, mat(random.choice(['#ff5040', '#50ff90', '#ffd040']), em=7), 0) for a in (-.7, 0, .7) for b in range(3)]
    [cx(-30 + i * 2.4, 9.9, .01, 1.2, .5, .02, mat('#f0c020', .6), 0, (0, 0, .5)) for i in range(26)]; luz(-8, -8, 15, 6000, '#a0b8ff', 10, 'AREA', (0, 8, 2)); luz(14, 2, 9, 2600, '#ffa050'); luz(-16, 4, 9, 2200, '#ff5080'); luz(0, 15, 12, 2600, '#4080ff', 6)
if n == 'vazio':
    ceu([(.3, '#0c0a16'), (.5, '#2c2844'), (.56, '#8880a8'), (.62, '#2c2844'), (1, '#08060e')], .8); cx(0, 40, -1, 300, 120, 1, mat('#14121e', .04, tex='r', c2='#1c1a2a', e=.15)); P = mat('#8c88a0', .8, tex='r', c2='#605c78', e=1.2)
    for i in range(46): esf(R(-32, 32), R(10, 42), R(.5, 15), R(.2, 1.5), P, (1, R(.6, 1), R(.5, 1.4)), ico=1)
    for i, c in enumerate(['#ff6a50', '#ffd050', '#ff80c0', '#60a0ff', '#ff9030']): x = (i - 2) * 6.6; cx(x, 15, 1.2 + (i % 2) * .5, 3.2, .18, 5.4, mat('#4c4860', .3, metal=.7), .1, (R(-.08, .08), R(-.12, .12), R(-.2, .2))); o = cx(x, 14.86, 1.5 + (i % 2) * .5, 2.6, .06, 4.8, mat(c, .1, em=.9), .05, (0, R(-.1, .1), R(-.15, .15))); luz(x, 13.4, 3.6, 160, c, 1)
    esf(0, 70, 22, 9, mat('#e8e4ff', em=2.4)); luz(0, 60, 24, 1.6, '#c0b8ff', tipo='SUN', alvo=(0, 0, 0)); luz(-8, -8, 15, 2600, '#b0a8e0', 10, 'AREA', (0, 6, 0))
c = bpy.data.cameras.new('c'); o = bpy.data.objects.new('c', c); S.collection.objects.link(o); S.camera = o; o.location = (0, -26, 4.9); o.rotation_euler = (math.radians(89.3), 0, 0); c.lens = 36 * 26 / 24.0; c.sensor_width = 36; c.dof.use_dof = True; c.dof.focus_distance = 30; c.dof.aperture_fstop = .22
S.render.engine = 'CYCLES'; S.cycles.device = 'CPU'; S.cycles.samples = int(os.environ.get('AM', 48)); S.cycles.use_denoising = True; S.cycles.max_bounces = 5; S.view_settings.view_transform = 'AgX'; S.view_settings.look = 'AgX - Punchy'; S.render.threads_mode = 'FIXED'; S.render.threads = int(os.environ.get('TH', 2)); S.render.resolution_x = int(1360 * esc); S.render.resolution_y = int(540 * esc); S.render.resolution_percentage = 100; S.render.filepath = out; bpy.ops.render.render(write_still=True)
