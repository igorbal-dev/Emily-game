#!/usr/bin/env python3
"""Собирает мини-игры и новые уровни: mN.src.html -> mN.html, lN.src.html -> lN.html. В исходнике:
     const IMG = __IMG__;  /*IMG: ключ ключ ...*/   — картинки: из art/race_img.json или из уровней (IMG + SIZE)
     const SND = __SND__;  /*SND: ключ ...*/        — записи: все play('…') из кода + перечисленные тут
   Записи берутся из art/voice_new.json и всех уровней. Нет записи — сборка останавливается.
   Запуск: python3 tools/build_minigames.py"""
import json, re, glob, sys
ONLY = set(sys.argv[1:])   # python3 tools/build_minigames.py l43 m6 — собрать только эти (без аргументов — все)
lv_img, lv_size, snd = {}, {}, {}
for f in sorted(glob.glob('l*.html'), key=lambda f: (f.endswith('src.html'), f)):
    if f.endswith('.src.html') or int(f[1:-5]) > 12: continue
    s = open(f).read()
    m = re.search(r'const IMG = (\{.*?\});', s); lv_img.update(json.loads(m.group(1)) if m else {})
    m = re.search(r'const SIZE = (\{.*?\});', s); lv_size.update(json.loads(m.group(1)) if m else {})
    m = re.search(r'const SND = (\{.*?\});', s); snd.update(json.loads(m.group(1)) if m else {})
snd.update(json.load(open('art/voice_new.json')))
race = json.load(open('art/race_img.json')); talk = json.load(open('art/talk_img.json')); race.update(talk)
def expand(words):
    out = []
    for w in words:
        m = re.match(r'(.*)\{(\d+)\.\.(\d+)\}(.*)$', w)
        if m: out += [f'{m.group(1)}{i}{m.group(4)}' for i in range(int(m.group(2)), int(m.group(3)) + 1)]; continue
        m = re.match(r'(.*?)\{([^{}]*,[^{}]*)\}(.*)$', w)            # emily_{idle,blink}_out
        out += expand([f'{m.group(1)}{a}{m.group(3)}' for a in m.group(2).split(',')]) if m else [w]
    return out
for src_f in sorted(glob.glob('m*.src.html')) + sorted(glob.glob('l*.src.html')):
    if ONLY and src_f.replace('.src.html', '') not in ONLY: continue
    src = open(src_f).read()
    ik = expand(re.search(r'/\*IMG:(.*?)\*/', src, re.S).group(1).split())
    img = {}
    lvl = src_f.startswith('l')   # уровни: сначала картинки уровней 0–12 (mark_laugh дома, а не на беговеле из гонок)
    for k in ik:
        if lvl and k.startswith('mark_') and k in lv_img and k in lv_size and k not in talk: img[k] = [lv_img[k], *lv_size[k]]
        elif k in race: img[k] = race[k]
        elif k in lv_img and k in lv_size: img[k] = [lv_img[k], *lv_size[k]]
        else: raise SystemExit(f'{src_f}: нет картинки {k}')
    used = {k for k in re.findall(r"""play\(\s*['"]([a-z]\w*)['"]""", src) if not k.endswith('_')}
    used |= {k for k in re.findall(r"['\"]([a-z]+\d*_\w+)['\"]", src) if k in snd}   # say('…'), T.repeat('…') и т. п.
    used |= set(expand(re.search(r'/\*SND:(.*?)\*/', src, re.S).group(1).split()))
    m = re.search(r'const SAY = \{(.*?)\n\};', src, re.S)                    # фразы без записи — голос браузера (js/mini.js)
    say = set(re.findall(r'^\s*(\w+):', m.group(1), re.M)) if m else set()
    used |= say
    missing = sorted(k for k in used if k not in snd and k not in say)
    if missing: raise SystemExit(f'{src_f}: нет записи: ' + ', '.join(missing))
    out = src.replace('__IMG__', json.dumps(img)).replace('__SND__', json.dumps({k: snd[k] for k in sorted(used) if k in snd}))
    dst = src_f.replace('.src.html', '.html'); open(dst, 'w').write(out)
    print(f'{dst}: {len(img)} картинок, {len(used)} записей')
