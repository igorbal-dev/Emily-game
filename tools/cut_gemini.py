#!/usr/bin/env python3
"""Нарезка листов поз из Gemini (for_gemini/out/*.jpg) на отдельные позы с прозрачным фоном.

    .scratch/venv/bin/python tools/cut_gemini.py            # все листы
    .scratch/venv/bin/python tools/cut_gemini.py paul_emotions

- Фон — белый, соединённый с краем листа (заливка от краёв): белое внутри героя (носки, блики, горошек) остаётся.
- Край героя смягчается (полупрозрачная кайма вместо белого ореола).
- Кусочки (слёзы, помпон, палочка) приписываются к позе по клетке сетки (колонки × ряды листа).
Результат: art_source/gemini/cut/<лист>/<поза>.png (обрезано по герою). Дальше — tools/gemini_game.py."""
import os, sys
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage

OUT = 'art_source/gemini/cut/'
# лист → (колонки, ряды, имена поз по порядку: слева направо, сверху вниз)
SHEETS = {
    'paul_emotions': (4, 2, ['angry', 'cry', 'pull', 'give', 'sorry', 'laugh', 'back', 'freeze']),
    'isabel_emotions': (5, 2, ['angry', 'cry', 'pull', 'give', 'sorry', 'laugh', 'back', 'freeze', 'offended', 'scared']),
    'kids_winter': (4, 2, ['paul_idle', 'paul_talk', 'paul_wave', 'paul_walk', 'isabel_idle', 'isabel_talk', 'isabel_wave', 'isabel_walk']),
    'emily_emotions': (4, 2, ['stopp', 'hips', 'sorry', 'cry', 'stick', 'ballet', 'think', 'cold']),
    'emily_winter': (4, 2, ['idle', 'talk', 'wave', 'walk', 'run', 'jump', 'stopp', 'sit']),
    'heike_outdoor': (4, 1, ['idle', 'talk', 'wave', 'crouch']),
    'emily_winter_faces': (4, 1, ['idle', 'blink', 'mouth1', 'mouth2']),
    'abiha_winter_faces': (4, 1, ['idle', 'blink', 'mouth1', 'mouth2']),
    'kids_winter_emotions': (5, 2, ['paul_angry', 'paul_cry', 'paul_sorry', 'paul_laugh', 'paul_sit',
                                    'isabel_angry', 'isabel_laugh', 'isabel_sorry', 'isabel_throw', 'isabel_sit']),
    'emily_winter_emotions': (4, 2, ['hurt', 'sorry', 'hips', 'cry', 'give', 'cold', 'reach', 'laugh']),
    'emily_kita': (4, 2, ['give', 'sad', 'laugh', 'walk', 'crouch', 'reach', 'comfort', 'sit']),
    'abiha_emotions': (4, 2, ['cry', 'sad', 'sorry', 'offended', 'cold_out', 'cry_out', 'sorry_out', 'angry_out']),
    'heike_more': (4, 2, ['warn', 'sweep', 'crouch', 'back', 'lift', 'clap', 'give', 'think']),
    'kids_kita': (4, 2, ['paul_carry', 'paul_walk', 'paul_sit', 'paul_crouch', 'isabel_press', 'isabel_walk', 'isabel_sit', 'isabel_crouch']),
    'emily_out_more': (3, 2, ['cry', 'sorry', 'stopp', 'hips', 'give', 'think']),
    'abiha_more': (4, 2, ['sitchair', 'give', 'comfort', 'think2', 'stopp', 'hips', 'reach', 'crouch']),
    'abiha_winter': (4, 2, ['idle', 'wave', 'run', 'jump', 'sit', 'push', 'crouch', 'walk']),
}


def background(a):
    """маска фона: светлые малонасыщенные пиксели, связанные с краем листа"""
    rgb = a[..., :3].astype(int)
    mx, mn = rgb.max(2), rgb.min(2)
    light = (mn > 232) & (mx - mn < 22)
    lab, n = ndimage.label(light)
    edge = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
    # большие замкнутые белые просветы (между ногами, между рукой и телом) — тоже фон; мелкое белое (носки, блики) остаётся
    sizes = ndimage.sum(np.ones_like(lab), lab, index=np.arange(1, n + 1))
    pure = (mn > 240)
    objs = ndimage.find_objects(lab)
    def gap(i, s):
        ys, xs = objs[i]; h, w = ys.stop - ys.start, xs.stop - xs.start
        return (s > 2500 or (s > 250 and h > 3.5*w)) and pure[objs[i]][lab[objs[i]] == i + 1].mean() > 0.9
    big = {i + 1 for i, s in enumerate(sizes) if gap(i, s)}
    return np.isin(lab, list(edge | big))


def cut(name):
    cols, rows, names = SHEETS[name]
    im = Image.open(f'for_gemini/out/{name}.jpg').convert('RGB')
    a = np.asarray(im)
    H, W = a.shape[:2]
    bg = background(a)
    fg = ~bg
    fg = ndimage.binary_opening(fg, iterations=1)
    # мягкий край: альфа по «белизне» в кайме шириной 2 px (4 px у объёмных)
    soft3d = name.startswith(('emily', 'abiha'))          # объёмные листы: светлые пряди волос — кайма шире
    ring = fg & ndimage.binary_dilation(bg, iterations=4 if soft3d else 2)
    lum = a.astype(float).min(2)
    alpha = np.where(fg, 255.0, 0.0)
    soft = np.clip((255 - lum)/(255 - (170 if soft3d else 200)), 0, 1)*255
    alpha[ring] = np.minimum(alpha[ring], np.maximum(soft[ring], 0))
    alpha = np.asarray(Image.fromarray(alpha.astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.6))).astype(float)
    alpha[~ndimage.binary_dilation(fg, iterations=1)] = 0
    # цвет в кайме: убираем примесь белого (un-premultiply от белого фона)
    rgbf = a.astype(float)
    al = np.maximum(alpha/255, 1e-3)[..., None]
    fix = np.clip((rgbf - 255*(1 - al))/al, 0, 255)
    rgbf = np.where((alpha < 250)[..., None] & (alpha > 0)[..., None], fix, rgbf)
    rgba = np.dstack([rgbf, alpha]).astype(np.uint8)
    # части → клетки сетки
    lab, n = ndimage.label(alpha > 40)
    objs = ndimage.find_objects(lab)
    cells = {i: [] for i in range(cols*rows)}
    for i, sl in enumerate(objs, 1):
        ys, xs = sl
        area = (lab[sl] == i).sum()
        if area < 60: continue
        cy, cx = ndimage.center_of_mass(lab == i) if area < 4000 else ((ys.start + ys.stop)/2, (xs.start + xs.stop)/2)
        c = min(cols - 1, int(cx/(W/cols))); r = min(rows - 1, int(cy/(H/rows)))
        cells[r*cols + c].append(i)
    os.makedirs(OUT + name, exist_ok=True)
    for idx, pose in enumerate(names):
        ids = cells[idx]
        if not ids: print(f'{name}: нет позы {pose}'); continue
        m = np.isin(lab, ids)
        m = ndimage.binary_dilation(m, iterations=2)
        ys, xs = np.where(m)
        y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
        part = rgba[y0:y1, x0:x1].copy()
        part[..., 3] = np.where(m[y0:y1, x0:x1], part[..., 3], 0)
        Image.fromarray(part, 'RGBA').save(f'{OUT}{name}/{pose}.png')
        print(f'{name}/{pose}: {x1 - x0}×{y1 - y0}, кусочков {len(ids)}')


if __name__ == '__main__':
    for s in (sys.argv[1:] or [k for k in SHEETS if os.path.exists(f'for_gemini/out/{k}.jpg')]):
        cut(s)
