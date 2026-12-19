#!/usr/bin/env python3
"""Позы из листов Gemini → картинки героев для игры (ключи в art/talk_img.json).

    .scratch/venv/bin/python tools/cut_gemini.py      # сначала нарезка листов
    .scratch/venv/bin/python tools/gemini_game.py     # потом это

- Масштаб: стоящая поза листа = рост старой картинки «стоит» этого героя (логические единицы IMG), × поправка на шапку.
  Все позы одного листа — в одном масштабе, ноги внизу по центру картинки (как в js/talk.js: картинки поз
  выравниваются по низу и по центру относительно позы idle).
- Файлы — webp вдвое крупнее логического размера (резче на iPad), в IMG — логический размер.
- Новые наряды: '_win' — зима (Эмили, Пауль, Изабель, Хайке); Абиха зимой — прежний '_out' (тот же розовый пуховик).
- Лица для разговора (моргнуть, рот) у зимних Эмили и Абихи — с отдельного листа *_winter_faces: вклеивается только
  лицо (мягкий овал), чтобы при разговоре не дёргалась поза.
Результат: assets/img/<хеш>.webp, ключи в art/talk_img.json."""
import json, os, hashlib
import numpy as np
from PIL import Image, ImageFilter

CUT = 'art_source/gemini/cut/'
RES = 2  # во сколько раз файл крупнее логического размера

# старая поза «стоит» героя: рост фигуры и отступ снизу в логических единицах IMG
REF = {
    'paul':   dict(H=379.0, pad=8.6),     # assets/img/2e2f9602a3ab.svg 240×420
    'isabel': dict(H=410.9, pad=8.6),     # 7961dcd89080.svg 240×420 (с причёской)
    'sommer': dict(H=588.7, pad=7.3),     # Хайке, fad565d14ea5.svg 300×600
    'emily_shoes': dict(H=401.0, pad=3.0),  # f3c638bc729d.webp 208×407
    'emily_out': dict(H=402.0, pad=2.0),    # 75212f3d100c.webp 220×407 (куртка без шапки)
    'abiha_out': dict(H=367.0, pad=4.0),    # 6d71ed799083.webp 141×375 (пуховик и шапка)
    'abiha_in': dict(H=353.0, pad=4.0),     # abiha_idle fa848f76752c.webp 252×361 (дома: футболка, штаны)
}

# лист: [(герой, опора роста, поза стоит на листе, поправка роста, {поза листа: ключ игры})]
SETS = {
    'paul_emotions': [('paul', 'paul', 'angry', 1.0, {p: f'paul_{p}' for p in
                       ['angry', 'cry', 'pull', 'give', 'sorry', 'laugh', 'back', 'freeze']})],
    'isabel_emotions': [('isabel', 'isabel', 'angry', 1.0, {p: f'isabel_{p}' for p in
                         ['angry', 'cry', 'pull', 'give', 'sorry', 'laugh', 'back', 'freeze', 'offended', 'scared']})],
    'kids_winter': [('paul', 'paul', 'paul_idle', 1.04, {f'paul_{p}': f'paul_{p}_win' for p in ['idle', 'talk', 'wave', 'walk']}),
                    ('isabel', 'isabel', 'isabel_idle', 1.0, {f'isabel_{p}': f'isabel_{p}_win' for p in ['idle', 'talk', 'wave', 'walk']})],
    'emily_emotions': [('emily', 'emily_shoes', 'hips', 1.0, {p: f'emily_{p}_shoes' for p in
                        ['stopp', 'hips', 'sorry', 'cry', 'stick', 'ballet', 'think', 'cold']})],
    'emily_winter': [('emily', 'emily_out', 'idle', 1.07, {p: f'emily_{p}_win' for p in
                      ['talk', 'wave', 'walk', 'run', 'jump', 'stopp', 'sit']})],
    'heike_outdoor': [('sommer', 'sommer', 'idle', 1.0, {p: f'sommer_{p}_win' for p in ['idle', 'talk', 'wave', 'crouch']})],
    # вторая волна (19.12 днём): эмоции в зимнем, недостающие позы в садике, Абиха, Хайке, Эмили в куртке
    'kids_winter_emotions': [('paul', 'paul', 'paul_sorry', 1.04, {f'paul_{p}': f'paul_{p}_win' for p in ['angry', 'cry', 'sorry', 'laugh', 'sit']}),
                             ('isabel', 'isabel', 'isabel_sorry', 1.0, {f'isabel_{p}': f'isabel_{p}_win' for p in ['angry', 'laugh', 'sorry', 'throw', 'sit']})],
    'emily_winter_emotions': [('emily', 'emily_out', 'hips', 1.07, {p: f'emily_{p}_win' for p in ['hurt', 'sorry', 'hips', 'cry', 'give', 'cold', 'reach', 'laugh']})],
    'emily_kita': [('emily', 'emily_shoes', 'sad', 1.0, {p: f'emily_{p}_shoes' for p in ['give', 'sad', 'laugh', 'walk', 'crouch', 'reach', 'comfort', 'sit']})],
    'abiha_emotions': [('abiha', 'abiha_in', 'sad', 1.0, {p: f'abiha_{p}' for p in ['cry', 'sad', 'sorry', 'offended']}),
                       ('abiha', 'abiha_out', 'sorry_out', 1.0, {f'{p}_out': f'abiha_{p}_out' for p in ['cold', 'cry', 'sorry', 'angry']})],
    'heike_more': [('sommer', 'sommer', 'warn', 1.0, {p: f'sommer_{p}' for p in ['warn', 'sweep', 'crouch', 'back', 'lift', 'clap', 'give', 'think']})],
    'kids_kita': [('paul', 'paul', 'paul_carry', 1.0, {f'paul_{p}': f'paul_{p}' for p in ['carry', 'walk', 'sit', 'crouch']}),
                  ('isabel', 'isabel', 'isabel_walk', 1.02, {f'isabel_{p}': f'isabel_{p}' for p in ['press', 'walk', 'sit', 'crouch']})],
    'abiha_more': [('abiha', 'abiha_in', 'hips', 1.0, {'sitchair': 'abiha_sitchair', 'give': 'abiha_give', 'comfort': 'abiha_comfort', 'think2': 'abiha_think2', 'stopp': 'abiha_stopp', 'hips': 'abiha_hips', 'reach': 'abiha_reach', 'crouch': 'abiha_crouch'})],
    'emily_out_more': [('emily', 'emily_out', 'hips', 1.0, {p: f'emily_{p}_out' for p in ['cry', 'sorry', 'stopp', 'hips', 'give', 'think']})],
    'abiha_winter': [('abiha', 'abiha_out', 'idle', 1.0, {p: f'abiha_{p}_out' for p in
                      ['wave', 'run', 'jump', 'sit', 'push', 'crouch', 'walk']})],
}
# лица: лист *_faces (4 одинаковые позы: idle, blink, mouth1, mouth2) → поза стоит + вклеенные лица
FACES = {
    'emily_winter_faces': ('emily_out', 1.07, 'emily_{}_win', 'emily_winter', 'idle'),
    'abiha_winter_faces': ('abiha_out', 1.0, 'abiha_{}_out', 'abiha_winter', 'idle'),
}
# позы, которых нет в новом наряде: ключ → такой же, как у похожей позы (иначе игра взяла бы позу в другой одежде)
ALIAS = {
    'paul_blink_win': 'paul_idle_win', 'paul_jump_win': 'paul_wave_win', 'paul_hide_win': 'paul_idle_win',
    'isabel_blink_win': 'isabel_idle_win', 'isabel_jump_win': 'isabel_wave_win', 'isabel_hide_win': 'isabel_idle_win',
    'sommer_blink_win': 'sommer_idle_win',
    'emily_surprised_win': 'emily_mouth2_win', 'emily_crouch_win': 'emily_sit_win',
    'emily_counting_win': 'emily_talk_win', 'emily_ball_win': 'emily_idle_win',
    'emily_cry': 'emily_cry_shoes', 'emily_sorry': 'emily_sorry_shoes', 'emily_think': 'emily_think_shoes',   # в группе (без суффикса)
    'abiha_laugh_out': 'abiha_jump_out', 'abiha_cross_out': 'abiha_idle_out', 'abiha_peace_out': 'abiha_wave_out',
    'abiha_walkf_out': 'abiha_walk_out', 'abiha_think_out': 'abiha_idle_out',
}


def load(sheet, pose):
    return Image.open(f'{CUT}{sheet}/{pose}.png').convert('RGBA')


def feet_cx(im):
    a = np.asarray(im)[..., 3]
    ys, xs = np.where(a > 60)
    bot = ys.max()
    return xs[ys > bot - 0.08*(bot - ys.min())].mean()


def place(im, scale, pad):
    """масштаб, ноги по центру, отступ снизу; возвращает картинку RES× и логический размер"""
    k = scale*RES
    im = im.resize((max(1, round(im.width*k)), max(1, round(im.height*k))), Image.LANCZOS)
    cx = feet_cx(im)
    half = max(cx, im.width - cx) + 2*RES
    W = int(np.ceil(2*half)); P = round(pad*RES); H = im.height + P + 2*RES
    c = Image.new('RGBA', (W, H)); c.alpha_composite(im, (round(half - cx), H - P - im.height))
    return c


def save(im, key, table):
    os.makedirs('assets/img', exist_ok=True)
    tmp = '.scratch/gemini_tmp.webp'; im.save(tmp, 'WEBP', quality=86, method=6)
    h = hashlib.sha1(open(tmp, 'rb').read()).hexdigest()[:12]
    dst = f'assets/img/{h}.webp'; os.replace(tmp, dst)
    old = table.get(key)
    if old and old[0] != dst and os.path.exists(old[0]) and not any(v[0] == old[0] for k, v in table.items() if k != key):
        os.remove(old[0])
    table[key] = [dst, round(im.width/RES), round(im.height/RES)]
    return dst


def height(im):
    ys = np.where(np.asarray(im)[..., 3].max(1) > 60)[0]
    return ys.max() - ys.min() + 1


def paste_face(base, var, box):
    """вклеить лицо варианта в позу: сдвиг подбирается по совпадению картинок в овале лица"""
    b = np.asarray(base).astype(float); v = np.asarray(var).astype(float)
    x0, y0, x1, y1 = box
    best = None
    for dy in range(-30, 31, 2):
        for dx in range(-40, 41, 2):
            ys, xs = slice(y0 + dy, y1 + dy), slice(x0 + dx, x1 + dx)
            if y0 + dy < 0 or x0 + dx < 0 or y1 + dy > v.shape[0] or x1 + dx > v.shape[1]: continue
            d = np.abs(v[ys, xs, :3] - b[y0:y1, x0:x1, :3]).mean()
            if best is None or d < best[0]: best = (d, dx, dy)
    _, dx, dy = best
    for ddy in (-1, 0, 1):          # уточнить ±1
        for ddx in (-1, 0, 1):
            ys, xs = slice(y0 + dy + ddy, y1 + dy + ddy), slice(x0 + dx + ddx, x1 + dx + ddx)
            d = np.abs(v[ys, xs, :3] - b[y0:y1, x0:x1, :3]).mean()
            if d < best[0]: best = (d, dx + ddx, dy + ddy)
    _, dx, dy = best
    h, w = y1 - y0, x1 - x0
    yy, xx = np.mgrid[0:h, 0:w]
    e = ((xx - w/2)/(w/2))**2 + ((yy - h/2)/(h/2))**2
    m = np.clip((1 - e)/0.3, 0, 1)[..., None]
    out = b.copy()
    out[y0:y1, x0:x1, :3] = b[y0:y1, x0:x1, :3]*(1 - m) + v[y0 + dy:y1 + dy, x0 + dx:x1 + dx, :3]*m
    return Image.fromarray(out.astype(np.uint8), 'RGBA')


def main():
    table = json.load(open('art/talk_img.json'))
    made = {}
    for sheet, groups in SETS.items():
        if not os.path.isdir(CUT + sheet): print('нет нарезки', sheet); continue
        for hero, ref, stand, fix, poses in groups:
            s = REF[ref]['H']*fix/height(load(sheet, stand))
            for pose, key in poses.items():
                made[key] = save(place(load(sheet, pose), s, REF[ref]['pad']), key, table)
    for sheet, (ref, fix, pat, main_sheet, stand) in FACES.items():
        if not os.path.isdir(CUT + sheet): print('нет нарезки', sheet); continue
        base = load(sheet, 'idle')
        # масштаб — как у листа с позами (рост стоящей позы), чтобы лицо и позы совпадали
        s = REF[ref]['H']*fix/height(base)
        # овал лица: по пропорциям головы (доли ширины/высоты фигуры)
        W, H = base.size
        a = np.asarray(base)[..., 3]; ys, xs = np.where(a > 60); top = ys.min()
        box = (int(W*0.30), int(top + H*0.17), int(W*0.70), int(top + H*0.36))
        for pose in ['idle', 'blink', 'mouth1', 'mouth2']:
            if pose == 'idle': im = base
            else:
                v = load(sheet, pose); c = Image.new('RGBA', base.size); c.alpha_composite(v.crop((0, 0, *base.size)))
                im = paste_face(base, c, box)
            made[pat.format(pose)] = save(place(im, s, REF[ref]['pad']), pat.format(pose), table)
    for k, src in ALIAS.items():
        if src in table: table[k] = list(table[src])
    json.dump(table, open('art/talk_img.json', 'w'), indent=1)
    print(len(made), 'картинок,', len(ALIAS), 'замен; ключи:', ' '.join(sorted(made)))


if __name__ == '__main__':
    main()
