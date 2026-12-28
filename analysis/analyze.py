import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
#!/usr/bin/env python3
"""Master pipeline: single source of truth = measurements.json.
Re-run after ANY change (crown/feet pick, calibration, anchor) to regenerate:
  - annotated PNGs: thin foot->crown lines, endpoint markers, 1 m scale bars,
    deck depth ladder (5/10/15/20/25 m) where rail geometry exists
  - FINDINGS.md: auto summary (metric + ft/in), global-bundle height, anchor status
  - CHANGELOG.md: hash-triggered entry with per-frame diff
Method: global bundle over all both-subject frames. Shared H_BridgeGuy (same person),
per-frame camera height/pitch/Z_girl/Z_BridgeGuy; anchor pins Z_BridgeGuy(P3).
Usage: python3 analyze.py
"""
import json, os, math, hashlib, datetime
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy.optimize import least_squares

HERE = os.path.dirname(os.path.abspath(__file__))
MJ = os.path.join(HERE, 'measurements.json')
OUT = os.path.join(HERE, 'annotated')
os.makedirs(OUT, exist_ok=True)
F = '/usr/share/fonts/adwaita-mono-fonts/AdwaitaMono-Bold.ttf'
f22 = ImageFont.truetype(F, 22); f19 = ImageFont.truetype(F, 19)
G = (0, 230, 118); M = (255, 82, 82); Y = (255, 215, 0); C = (0, 220, 255)

def ftin(m):
    t = m / 0.3048; ft = int(t); inch = round((t - ft) * 12)
    if inch == 12: ft += 1; inch = 0
    return f"{ft}'{inch:02d}\""

def txt(d, xy, s, font, fill):
    x, y = xy
    for dx in (-1, 0, 1):
        for dy in (-1, 0, 1):
            if dx or dy: d.text((x + dx, y + dy), s, font=font, fill=(0, 0, 0))
    d.text((x, y), s, font=font, fill=fill)


def draw_elevation(d, size, hc, th, Zg, Zm, H, fr):
    W, Hh = size
    pw, ph = 580, 350
    px = W - pw - 12 if W > 1400 else W - pw - 12
    py = 12 if W > 1400 else Hh - ph - 12
    d.rectangle([px, py, px + pw, py + ph], fill=(0, 0, 0, 215))
    txt(d, (px + 12, py + 8), 'SIDE ELEVATION (horiz true, vert x4)', f19, (255, 255, 255))
    s = (pw - 90) / (Zm + 3.0)          # horizontal px per metre
    ve = 4.0                           # vertical exaggeration
    gy = py + 200                      # ground line
    cx0 = px + 45
    d.line([(cx0 - 25, gy), (px + pw - 15, gy)], fill=(200, 200, 200, 255), width=2)
    txt(d, (px + pw - 110, gy + 4), 'deck plane', f19, (200, 200, 200, 255))
    camy = gy - hc * s * ve
    d.ellipse([cx0 - 5, camy - 5, cx0 + 5, camy + 5], fill=C + (255,))
    d.line([(cx0, camy), (cx0, gy)], fill=C + (255,), width=1)
    txt(d, (cx0 - 30, camy - 26), f"camera {ftin(hc)}", f19, C + (255,))
    gx, mx = cx0 + Zg * s, cx0 + Zm * s
    for x, hgt, col, lab in ((gx, Hg, G, f'ABIGAIL {ftin(Hg)}'), (mx, H, M, f'BRIDGE GUY {ftin(H)}')):
        top = gy - hgt * s * ve
        d.line([(x, gy), (x, top)], fill=col + (255,), width=3)
        d.line([(cx0, camy), (x, gy)], fill=col + (90,), width=1)
        d.line([(cx0, camy), (x, top)], fill=col + (90,), width=1)
        txt(d, (x - 190 if x > px + pw - 220 else x - 40, top - 24), lab, f19, col + (255,))
    for ydim, x1, col, lab in ((gy + 45, gx, G, f'Z_Abigail {Zg:.1f} m / {ftin(Zg)}'),
                               (gy + 80, mx, M, f'Z_BridgeGuy {Zm:.1f} m / {ftin(Zm)}')):
        d.line([(cx0, ydim), (x1, ydim)], fill=col + (255,), width=2)
        d.line([(cx0, ydim - 5), (cx0, ydim + 5)], fill=col + (255,), width=2)
        d.line([(x1, ydim - 5), (x1, ydim + 5)], fill=col + (255,), width=2)
        txt(d, (cx0 + 8, ydim + 6), lab, f19, col + (255,))
    txt(d, (px + 12, py + ph - 24), f"{fr['id']} pitch {math.degrees(th):.1f} deg; anchor {ftin(Zanchor)}", f19, Y + (255,))

cfg = json.load(open(MJ))
cal = cfg['calibration']; f = cal['f_px']; Hg = cal['Hg_m']
Zanchor = cal['anchor']['Z_man_m']; Zlo, Zhi = cal['anchor']['range_m']

frames = []
for fr in cfg['frames']:
    im = Image.open(os.path.join(ROOT, fr['src'])).convert('RGB')
    if fr.get('upright'): im = im.rotate(-90, expand=True)
    fr['_im'] = im; fr['_cx'] = im.size[0] / 2; fr['_cy'] = im.size[1] / 2
    frames.append(fr)
both = [fr for fr in frames if fr.get('abigail') and fr.get('bridge_guy')
        and fr['abigail'].get('crown') and fr['bridge_guy'].get('crown')]

# ---------- global bundle ----------
# params: [H] + per both-frame [hc, th, Zg, Zm]
idx = {fr['id']: i for i, fr in enumerate(both)}
def unpack(u):
    H = u[0]; per = {}
    for fr in both:
        i = idx[fr['id']]
        per[fr['id']] = u[1 + 4 * i: 5 + 4 * i]
    return H, per
def resid(u):
    H, per = unpack(u); out = []
    for fr in both:
        hc, th, Zg, Zm = per[fr['id']]
        cy = fr['_cy']
        ab, bg = fr['abigail'], fr['bridge_guy']
        w = 0.3 if 'coarse' in ab.get('quality', '') or 'coarse' in bg.get('quality', '') else 1.0
        out += [w * (f * math.tan(math.atan(hc / Zg) - th) - (ab['feet'][1] - cy)),
                w * (f * math.tan(math.atan((hc - Hg) / Zg) - th) - (ab['crown'][1] - cy)),
                w * (f * math.tan(math.atan(hc / Zm) - th) - (bg['feet'][1] - cy)),
                w * (f * math.tan(math.atan((hc - H) / Zm) - th) - (bg['crown'][1] - cy))]
    out.append(10.0 * (per['P3'][3] - Zanchor))
    return out
u0 = [1.8]
for fr in both:
    u0 += [0.65, 0.06 if fr.get('upright') else 0.35, 7.0, Zanchor]
lo = [1.4]; hi = [2.1]
for fr in both:
    lo += [0.2, -0.3, 1.0, 8.0]; hi += [2.0, 0.6, 40.0, 40.0]
sol = least_squares(resid, u0, bounds=(lo, hi))
H, per = unpack(sol.x)
rms = np.sqrt(np.mean(np.array(resid(sol.x)) ** 2))

# ---------- draw + per-frame results ----------
results = []
for fr in frames:
    im = fr['_im']; cx, cy = fr['_cx'], fr['_cy']
    d = ImageDraw.Draw(im, 'RGBA')
    ab, bg = fr.get('abigail'), fr.get('bridge_guy')
    res = {'id': fr['id'], 't': fr['t'], 'quality': []}
    if fr['id'] in per:
        hc, th, Zg, Zm = per[fr['id']]
    else:
        hc = th = None
        Zg = f * Hg / (ab['feet'][1] - ab['crown'][1]) if ab and ab.get('crown') else None
        Zm = H * f / (bg['feet'][1] - bg['crown'][1]) if bg and bg.get('crown') else None
    for sub, col, name in ((ab, G, 'ABIGAIL'), (bg, M, 'BRIDGE GUY')):
        if not sub or not sub.get('crown') or not sub.get('feet'): continue
        c, ft = sub['crown'], sub['feet']; dy = ft[1] - c[1]
        d.line([c, ft], fill=col + (255,), width=1)
        for p, lab in ((c, 'CROWN'), (ft, 'FEET')):
            d.ellipse([p[0] - 4, p[1] - 4, p[0] + 4, p[1] + 4], outline=col + (255,), width=1)
            d.line([(p[0] - 18, p[1]), (p[0] + 18, p[1])], fill=col + (255,), width=1)
            side = 1 if p[0] < im.size[0] - 300 else -1
            tx = p[0] + 24 if side > 0 else p[0] - 24 - 150
            txt(d, (tx, p[1] - 12 if p[1] > 130 else p[1] + 10), f'{lab} y={p[1]}', f19, col + (255,))
        side = 1 if c[0] < im.size[0] - 400 else -1
        mx = (c[0] + ft[0]) // 2; my = c[1] + dy // 3
        tx = mx + 24 if side > 0 else mx - 24 - 260
        txt(d, (tx, my - 12), f'{name} dy={dy}px', f22, col + (255,))
        res['quality'].append(f"{name}:{sub.get('quality','fine')}")
        res['dy_ab' if name == 'ABIGAIL' else 'dy_bg'] = dy
    # deck depth ladder (distance guide) where rails + pose known
    if fr.get('rails') and hc is not None:
        ml, cl = fr['rails']['left']; mr, cr = fr['rails']['right']
        last_ly = -100
        for Z in (5, 10, 15, 20, 25):
            y = cy + f * math.tan(math.atan(hc / Z) - th)
            if not (0 < y < im.size[1]): continue
            xl = max(0, min(im.size[0], (y - cl) / ml)); xr = max(0, min(im.size[0], (y - cr) / mr))
            d.line([(xl, y), (xr, y)], fill=Y + (140,), width=1)
            ly = max(y - 10, last_ly + 22); last_ly = ly
            d.line([(xr, y), (xr + 6, ly + 10)], fill=Y + (140,), width=1)
            txt(d, (min(im.size[0] - 190, xr + 8), ly), f'{Z} m / {ftin(Z)}', f19, Y + (255,))
    # side-elevation distance guide (both-subject frames)
    if fr['id'] in per and ab and bg and ab.get('crown') and bg.get('crown'):
        draw_elevation(d, im.size, hc, th, Zg, Zm, H, fr)
    d.rectangle([8, 8, 1010, 104], fill=(0, 0, 0, 230))
    txt(d, (14, 12), f"{fr['id']}  t={fr['t']:.3f}s", f22, (255, 255, 255))
    txt(d, (14, 40), "ABIGAIL=ref 5'04\"  BRIDGE GUY=target", f19, Y)
    zl = f"Z_Abigail ~{ftin(Zg)}" if Zg else "Z_Abigail n/v"
    zm = f"Z_BridgeGuy ~{ftin(Zm)}" if Zm else "Z_BridgeGuy n/v"
    txt(d, (14, 60), f'{zl} | {zm} (bundle; P3 anchored {ftin(Zanchor)})', f19, C)
    if bg and bg.get('crown') and Zm:
        dyb = bg['feet'][1] - bg['crown'][1]
        txt(d, (14, 80), f'calib f={f:.0f}px: {Zm/f*39.37:.2f} in/px @BG | H_BG(bundle)={H:.2f} m = {ftin(H)}', f19, Y)
    elif Zg:
        txt(d, (14, 80), f'calib f={f:.0f}px: {Zg/f*39.37:.2f} in/px @Abigail | deck-width check {ftin(cal["deck_width_check_m"])}', f19, Y)
    im.save(os.path.join(OUT, f"{fr['id']}_annotated.png"))
    res.update(Zg=Zg, Zm=Zm, hc=hc, pitch=math.degrees(th) if th is not None else None)
    results.append(res)

# ---------- FINDINGS.md ----------
now = datetime.datetime.now().isoformat(timespec='seconds')
h = hashlib.sha256(open(MJ,'rb').read() + open(os.path.join(HERE,'analyze.py'),'rb').read()).hexdigest()[:12]
L = [f'# FINDINGS (auto-generated {now}; measurements.json sha {h})\n',
     f"Calibration: {cal['camera']}; f={f} px; convention: {cal['convention']}.",
     f"Anchor: Z_BridgeGuy(P3)={Zanchor} m ({Zlo}-{Zhi}); status: {cal['anchor']['status']}."]
for rj in cal['anchor']['rejected']:
    L.append(f"REJECTED anchor: Z={rj['Z_m']} m ({rj['basis']}) -> {rj['result_m']} m: {rj['reason']}.")
L.append(f'\n## Global bundle (shared H, per-frame pose+depth): H_BridgeGuy = {H:.3f} m = {ftin(H)}; rms {rms:.2f}px\n')
L.append('| frame | t(s) | Abigail dy | BG dy | Z_Abigail | Z_BridgeGuy | pitch deg | h_cam m | quality |')
L.append('|---|---|---|---|---|---|---|---|---|')
for r in results:
    if r.get('dy_ab') and r.get('dy_bg'):
        L.append(f"| {r['id']} | {r['t']:.3f} | {r['dy_ab']} | {r['dy_bg']} | {r['Zg']:.2f} m / {ftin(r['Zg'])} | "
                 f"{r['Zm']:.2f} m / {ftin(r['Zm'])} | {r['pitch']:.1f} | {r['hc']:.2f} | {'; '.join(r['quality'])} |")
L.append('\n## Single-subject frames\n')
L.append('| frame | t(s) | subject dy | Z | note |')
L.append('|---|---|---|---|---|')
for r in results:
    if not (r.get('dy_ab') and r.get('dy_bg')):
        who = 'Abigail' if r.get('dy_ab') else 'BG'
        dy = r.get('dy_ab') or r.get('dy_bg'); Z = r['Zg'] or r['Zm']
        L.append(f"| {r['id']} | {r['t']:.3f} | {who} {dy} | {Z:.2f} m / {ftin(Z)} | {'; '.join(r['quality'])} |")
L.append(f'\n## Headline\nH_BridgeGuy = {H:.2f} m ({ftin(H)}) shared across {len(both)} both-subject frames; '
         f'Z_BridgeGuy approach {min(r["Zm"] for r in results if r.get("dy_ab") and r.get("dy_bg")):.1f}-'
         f'{max(r["Zm"] for r in results if r.get("dy_ab") and r.get("dy_bg")):.1f} m. '
         f'CONDITIONAL on anchor; vertex-convention ~ {H-0.05:.2f} m ({ftin(H-0.05)}).')
L.append('\nDistance guides: per-subject 1 m scale bar; deck depth ladder 5/10/15/20/25 m on P3/P4 (rail geometry).')
open(os.path.join(HERE, 'FINDINGS.md'), 'w').write('\n'.join(L) + '\n')

# ---------- CHANGELOG ----------
ph = os.path.join(HERE, '.last_hash'); pj = os.path.join(HERE, '.prev_measurements.json')
old = open(ph).read().strip() if os.path.exists(ph) else None
if old != h:
    diff = []
    if os.path.exists(pj):
        prev = json.load(open(pj)); pm = {x['id']: x for x in prev['frames']}
        for fr in cfg['frames']:
            o = pm.get(fr['id'])
            if o is None: diff.append(f"+{fr['id']}"); continue
            for k in ('abigail', 'bridge_guy', 'rails'):
                if o.get(k) != fr.get(k): diff.append(f"{fr['id']}.{k}")
        cur_ids = {x['id'] for x in cfg['frames']}
        for oid in pm:
            if oid not in cur_ids: diff.append('-' + oid)
        if prev['calibration'] != cfg['calibration']: diff.append('calibration')
    else:
        diff = ['initial snapshot']
    if not diff: diff = ['method/script change']
    with open(os.path.join(HERE, 'CHANGELOG.md'), 'a') as fh:
        fh.write(f"\n## {now}  sha {h}\n- changed: {', '.join(diff) or 'n/a'}\n- bundle H={H:.3f} m rms={rms:.2f}px\n")
    open(ph, 'w').write(h)
    clean = {**cfg, 'frames': [{k: v for k, v in fr.items() if not k.startswith('_')} for fr in cfg['frames']]}
    json.dump(clean, open(pj, 'w'), indent=1)
    print('CHANGELOG entry:', ', '.join(diff))
print(f'regenerated {len(results)} frames + FINDINGS.md (sha {h}); bundle H={H:.3f} m {ftin(H)} rms={rms:.2f}px')
for r in results:
    if r.get('dy_ab') and r.get('dy_bg'):
        print(f"  {r['id']}: Zg={r['Zg']:.2f} Zm={r['Zm']:.2f} pitch={r['pitch']:.1f} hc={r['hc']:.2f}")
