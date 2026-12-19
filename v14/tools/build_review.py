#!/usr/bin/env python3
"""Каталог фраз, которые Эмили ПОВТОРЯЕТ в микрофон, по уровням -> js/review_data.js
   (нужен мини-игре 7 «Theos Post» — повторение пройденного — и странице для родителей eltern.html).

   Откуда берётся:
     уровни 0–12  (lN.html)      — вызовы repeatAfter('ключ', …); тексты — TEXT страниц, записи — SND страниц;
     уровни 13+   (lN.src.html)  — T.repeat('ключ') / T.firm('ключ') / T.soft('ключ'); тексты — SAY уровня (или TEXT старых уровней),
                                   записи — art/voice_new.json и SND старых уровней (как в tools/build_minigames.py).
     Ключ собран в коде ('e_order_' + type, `e_ich_${id}`, T.repeat(model) внутри своей функции) — скрипт находит варианты сам;
     чего найти не смог — пишет в конце «не разобрано» (тогда добавить ключи в EXTRA ниже).
   В каталог попадают только фразы, у которых есть И текст, И запись; без дублей в одном уровне.
   Переводы для родителей — art/phrases_ru.json (ключ -> русский текст), подмешиваются в поле ru.
   Названия и наклейки уровней — LEVELS из index.html.

   Запуск (без аргументов, из корня репозитория): python3 tools/build_review.py
   Запускать после добавления уровней и после озвучки (фразы без записи пропускаются, пока записи нет)."""
import json, re, glob, os, subprocess, sys

os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
OUT = 'js/review_data.js'

# ---- то, что из кода автоматически не достать (старые уровни 0–12; они больше не меняются) ----
PLACES1 = 'tisch schrank sofa kiste'.split()
PLACES2 = 'baum busch rutsche schaukel sandkasten'.split()
EXTRA = {
    0: ['e_hallo', 'e_hallo_theo', 'e_hallo_emily', 'e_tschuess'],                       # уровень 0: practice(), без repeatAfter
    1: [f'e_{w}_{p}' for w in ('mark', 'theo', 'ich') for p in PLACES1],               # `e_${h.name}_${id}`, `e_ich_${id}`
    2: [f'e_{w}_{p}' for w in ('mark', 'theo', 'isabel', 'paul', 'ich') for p in PLACES2],
    6: ['e_wasser', 'e_seife', 'e_handtuch'],                                           # 'e_' + want
}
# «серии» — много одинаковых по форме фраз (прятки): в одной разминке из серии берётся не больше одной
SERIES = [(r'e_(mark|theo|isabel|paul|ich)_(%s)$' % '|'.join(PLACES1 + PLACES2), 'wo'), (r'e_c_', 'farbe'), (r'e_name_', 'obst'),
          (r'e_order_', 'order'), (r'e_cmd_', 'cmd'), (r'e_fang_', 'fang')]
DROP = {(11, 'e_fang_mich')}          # попало по началу ключа ('e_fang_' + имя), но это фраза из догонялок, на уровне её нет
# тексты, которых нет ни в TEXT, ни в SAY, ни в js/chunks.js
EXTRA_TEXT = {'e_hallo': 'Hallo!', 'e_hallo_theo': 'Hallo, Theo!', 'e_ja': 'Ja!', 'e_nein': 'Nein!'}

def js_str(s):                       # 'It\'s' -> It's
    return re.sub(r'\\(.)', r'\1', s)

# ---- тексты и записи ----
text, snd = {}, {}
TEXT_RE = re.compile(r"(\w+):\s*\[\s*'((?:[^'\\]|\\.)*)'\s*,\s*'\w'\s*\]")
SAY_RE = re.compile(r"""^\s*(\w+):\s*(?:'((?:[^'\\]|\\.)*)'|"((?:[^"\\]|\\.)*)")""", re.M)
old_pages = sorted((f for f in glob.glob('l*.html') if re.fullmatch(r'l\d+\.html', f) and int(f[1:-5]) <= 12), key=lambda f: int(f[1:-5]))
for f in old_pages:
    s = open(f, encoding='utf-8').read()
    m = re.search(r'const TEXT = (\{.*?\n\});', s, re.S)
    if m:
        for k, t in TEXT_RE.findall(m.group(1)): text.setdefault(k, js_str(t))
    m = re.search(r'const SND = (\{.*?\});', s)
    if m: snd.update(json.loads(m.group(1)))
snd.update(json.load(open('art/voice_new.json', encoding='utf-8')))
src_pages = sorted((f for f in glob.glob('l*.src.html') if re.fullmatch(r'l\d+\.src\.html', f)), key=lambda f: int(f[1:-9]))
say_of = {}
for f in src_pages:
    s = open(f, encoding='utf-8').read()
    m = re.search(r'const SAY = \{(.*?)\n\};', s, re.S)
    say_of[f] = {k: js_str(a or b) for k, a, b in SAY_RE.findall(m.group(1))} if m else {}
    for k, t in say_of[f].items(): text.setdefault(k, t)
# уровни 13–16: тексты лежат только в списке на озвучку voice-next.md («Ключи по порядку: …», дальше абзацы в том же порядке)
try:
    for sec in re.split(r'\n(?=#{1,3} )', open('voice-next.md', encoding='utf-8').read()):
        m = re.search(r'Ключи по порядку:\s*(.+)', sec)
        if not m: continue
        keys = [k.strip() for k in m.group(1).split(',')]
        paras = [p.replace('```', '').strip() for p in sec[m.end():].split('\n\n')]
        paras = [p for p in paras if p]
        if len(keys) == len(paras):
            for k, t in zip(keys, paras): text.setdefault(k, t)
except FileNotFoundError: pass
# фразы уровней 1–2 без текста в TEXT: склеиваем из кусочков js/chunks.js (нужен node; нет node — эти фразы пропускаются)
try:
    out = subprocess.run(['node', '-e', "const fs=require('fs');eval(fs.readFileSync('js/chunks.js','utf8')+';process.stdout.write(JSON.stringify(CHUNKS))')"],
                         capture_output=True, text=True, timeout=30).stdout
    for k, parts in json.loads(out).items():
        text.setdefault(k, re.sub(r'\s+', ' ', ' '.join(p.replace('…', '') for p in parts)).strip())
except Exception as e:
    print('предупреждение: js/chunks.js не прочитан (нужен node):', e, file=sys.stderr)
for k, t in EXTRA_TEXT.items(): text.setdefault(k, t)
clean = lambda t: re.sub(r'\s+', ' ', re.sub(r'\[[^\]]*\]', '', t)).strip()      # без тегов эмоций [happy]

# ---- какие ключи повторяет Эмили ----
def call_args(src, start):
    """текст аргументов вызова: src[start] — символ сразу после '('. Возвращает список аргументов верхнего уровня."""
    depth, i, q, args, cur = 0, start, None, [], ''
    while i < len(src):
        c = src[i]
        if q:
            cur += c
            if c == '\\': cur += src[i + 1]; i += 1
            elif c == q: q = None
        elif c in '\'"`': q = c; cur += c
        elif c in '([{': depth += 1; cur += c
        elif c in ')]}':
            if depth == 0: args.append(cur.strip()); return args
            depth -= 1; cur += c
        elif c == ',' and depth == 0: args.append(cur.strip()); cur = ''
        else: cur += c
        i += 1
    return args

def keys_of(expr, src, known, level, unresolved, depth=0):
    """ключи фраз, которые может дать выражение expr (первый аргумент повтора)."""
    out = []
    plain = re.sub(r"""(['"])([a-z]\w*)\1(?!\s*\+)""", lambda m: (out.append(m.group(2)), '')[1], expr)   # 'e_x', a ? 'e_x' : 'e_y'
    dyn = [] if level in EXTRA else re.findall(r"""(['"])([a-z]\w*)\1\s*\+""", plain) + [('`', p) for p in re.findall(r'`([a-z]\w*)\$\{', plain)]
    for q, pre in dyn:
        if re.fullmatch(r'e\d*_', pre) and re.search(r'\+\s*\(?\s*\w+\s*\+\s*\d', plain): continue      # 'e_' + (i + 1) — счёт
        if re.fullmatch(r'[a-z]+\d*_', pre):
            # 'e41_' + mine: все фразы Эмили с этим началом, которые нигде в коде не названы целиком (значит, собираются на ходу)
            cand = [k for k in known if k.startswith(pre) and not re.fullmatch(r'\d+', k[len(pre):])
                    and not re.search(r"""['"`]%s['"`]""" % re.escape(k), src)]
        else:
            cand = [k for k in known if k.startswith(pre) and re.fullmatch(r'[a-z0-9]+', k[len(pre):]) and not re.fullmatch(r'\d+', k[len(pre):])]
        if cand: out += cand
        elif depth == 0: unresolved.append(expr)
    m = re.fullmatch(r'[A-Za-z_$][\w$]*', expr)
    if m and depth < 2:
        # T.repeat(model) внутри своей функции: ищем, с какими фразами эту функцию вызывают
        found = False
        for fm in re.finditer(r'(?:function\s+(\w+)\s*\(([^)]*)\)|(?:const|let)\s+(\w+)\s*=\s*(?:async\s*)?\(([^)]*)\)\s*=>)', src):
            name, params = (fm.group(1) or fm.group(3)), [p.split('=')[0].strip() for p in (fm.group(2) or fm.group(4) or '').split(',')]
            if expr not in params or name in ('repeatAfter',): continue
            body = src[fm.end():fm.end() + 4000]
            if not re.search(r'(?:repeatAfter|T\.(?:repeat|firm|soft))\(\s*%s\b' % re.escape(expr), body): continue
            pos = params.index(expr)
            calls = 0
            for cm in re.finditer(r'(?<![\w.])%s\(' % re.escape(name), src):
                if src[max(0, cm.start() - 9):cm.start()].strip().endswith('function'): continue
                a = call_args(src, cm.end()); calls += 1
                if len(a) > pos and a[pos] != expr:
                    got = keys_of(a[pos], src, known, level, unresolved, depth + 1)
                    out += got; found = found or bool(got)
            if not calls: found = True                    # функцию никто не вызывает — нечего и искать
        if not found and depth == 0 and not (level in EXTRA): unresolved.append(expr)
    return out

levels, unresolved_all = {}, {}
def scan(level, src, call_re):
    known = [k for k in text if k in snd and k[0] == 'e']
    keys, unresolved = list(EXTRA.get(level, [])), []
    for m in re.finditer(call_re, src):
        if src[max(0, m.start() - 9):m.start()].strip().endswith('function'): continue      # объявление самой функции
        a = call_args(src, m.end())
        if a and a[0]: keys += keys_of(a[0], src, known, level, unresolved)
    seen, rows = set(), []
    for k in keys:
        if k in seen or re.fullmatch(r'e_\d+', k) or (level, k) in DROP: continue        # числа — отдельная тема (счёт), в повторение не берём
        seen.add(k)
        if k in snd and k in text and clean(text[k]): rows.append(k)
    levels[level] = rows
    if unresolved: unresolved_all[level] = sorted(set(unresolved))

for f in old_pages:
    scan(int(f[1:-5]), open(f, encoding='utf-8').read(), r'(?<![\w.])repeatAfter\(')
for f in src_pages:
    n = int(f[1:-9])
    if n > 12: scan(n, open(f, encoding='utf-8').read(), r'T\.(?:repeat|firm|soft)\(')

# ---- названия и наклейки уровней (карта) ----
idx = open('index.html', encoding='utf-8').read()
m = re.search(r'const LEVELS = ', idx)
LV = json.JSONDecoder().raw_decode(idx, m.end())[0] if m else []
try: ru = json.load(open('art/phrases_ru.json', encoding='utf-8'))
except FileNotFoundError: ru = {}

def series(k):
    for rx, name in SERIES:
        if re.match(rx, k): return name
    return None

review = []
for n in sorted(levels):
    for k in levels[n]:
        row = {'l': n, 'k': k, 'de': clean(text[k]), 'snd': snd[k]}
        if ru.get(k): row['ru'] = ru[k]
        if series(k): row['s'] = series(k)
        review.append(row)
lv_out = [{'de': l.get('de', ''), 'ru': l.get('ru', ''), 'pic': l.get('pic', '')} for l in LV]

with open(OUT, 'w', encoding='utf-8') as f:
    f.write('/* Собрано tools/build_review.py — руками не править. Фразы, которые Эмили повторяет в микрофон, по уровням:\n'
            '   l — уровень, k — ключ, de — текст, snd — запись, ru — перевод (art/phrases_ru.json), s — серия одинаковых по форме фраз.\n'
            '   REVIEW_LEVELS — название и наклейка уровня с карты (index.html LEVELS). Нужен мини-игре 7 (m7) и eltern.html. */\n')
    f.write('const REVIEW = [\n' + ',\n'.join(' ' + json.dumps(r, ensure_ascii=False) for r in review) + '\n];\n')
    f.write('const REVIEW_LEVELS = [\n' + ',\n'.join(' ' + json.dumps(l, ensure_ascii=False) for l in lv_out) + '\n];\n')

# ---- статистика ----
print(f'{OUT}: {len(review)} фраз в {sum(1 for n in levels if levels[n])} уровнях ({len({r["k"] for r in review})} разных ключей, '
      f'{len({r["de"].lower() for r in review})} разных текстов), уровней на карте: {len(LV)}')
print('по уровням: ' + '  '.join(f'{n}:{len(levels[n])}' for n in sorted(levels)))
no_ru = sorted({r['k'] for r in review if 'ru' not in r})
if no_ru: print(f'без перевода (art/phrases_ru.json): {len(no_ru)} — ' + ', '.join(no_ru[:40]) + (' …' if len(no_ru) > 40 else ''))
skipped = {}
for f in src_pages:
    n = int(f[1:-9]); s = open(f, encoding='utf-8').read()
    miss = sorted({k for k in re.findall(r"T\.(?:repeat|firm|soft)\(\s*'(\w+)'(?!\s*\+)", s) if k not in snd})
    if miss: skipped[n] = miss
if skipped: print('пока без записи (пропущены): ' + '; '.join(f'{n}: {", ".join(v)}' for n, v in sorted(skipped.items())))
if unresolved_all: print('не разобрано (добавить ключи в EXTRA в начале скрипта): ' + '; '.join(f'{n}: {", ".join(v)}' for n, v in sorted(unresolved_all.items())))
