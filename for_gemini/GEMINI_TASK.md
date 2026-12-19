# Картинки поз в Gemini (подписка Gemini Pro, через Chrome)

Зачем: у Пауля, Изабель, Эмили, Хайке и Абихи нет эмоций и зимней одежды. Сейчас в уровнях с конфликтами и зимой стоят заглушки
(обычная поза + слёзы кодом). Новые листы поз Claude нарежет и подставит в уровни 24–54.

Образцы — в `for_gemini/refs/`. Готовые листы класть в `for_gemini/out/` под именами из таблицы, ветка `claude/magical-maxwell-iqx16f`.

| Лист | Образец (приложить) | Сохранить как |
|---|---|---|
| 1. Пауль — эмоции | `refs/paul.png` | `out/paul_emotions.jpg` |
| 2. Изабель — эмоции | `refs/isabel.png` | `out/isabel_emotions.jpg` |
| 3. Пауль и Изабель — зима | `refs/paul.png` + `refs/isabel.png` | `out/kids_winter.jpg` |
| 4. Эмили — эмоции (в садике) | `refs/emily_shoes.png` | `out/emily_emotions.jpg` |
| 5. Эмили — зима | `refs/emily_jacket.png` | `out/emily_winter.jpg` |
| 6. Хайке — улица | `refs/heike.png` | `out/heike_outdoor.jpg` |
| 7. Абиха — зима | `refs/abiha_sheet.jpg` | `out/abiha_winter.jpg` |

---

## Промпт для Claude на Маке (вставить целиком в новую сессию Claude Code в приложении Claude, с Claude in Chrome)

```
Задача: сгенерировать 7 картинок в Gemini (gemini.google.com, я там вошёл, подписка Pro) через Chrome и положить их на GitHub.

1. Склонируй публичный репозиторий в папку ~/Emily-gemini (если её ещё нет):
   git clone --branch claude/magical-maxwell-iqx16f --single-branch https://github.com/igorbal-dev/Emily-game ~/Emily-gemini
   Прочитай ~/Emily-gemini/for_gemini/GEMINI_TASK.md — там таблица листов и промпты (раздел «Промпты»).
2. Для каждого листа по порядку: открой в Chrome новый чат на gemini.google.com, выбери модель для картинок
   (лучшую доступную — Nano Banana Pro / «Create images»), приложи файл-образец из ~/Emily-gemini/for_gemini/refs/,
   вставь промпт листа дословно и отправь. Каждый лист — в отдельном новом чате.
3. Посмотри результат. Если герой не похож на образец (другое лицо, причёска, цвета одежды, стиль), позы слиплись
   или есть текст/подписи — попроси исправить в том же чате («Keep the character exactly as in the reference, …») — не больше 2 раз.
4. Скачай картинку в полном размере (кнопка скачивания) и сохрани как ~/Emily-gemini/for_gemini/out/<имя из таблицы>.
5. Когда все листы готовы: cd ~/Emily-gemini && git add for_gemini/out && git commit -m "Gemini: листы поз" && git push
   Если push не проходит (нет доступа к GitHub из терминала) — в Chrome открой
   https://github.com/igorbal-dev/Emily-game/tree/claude/magical-maxwell-iqx16f/for_gemini , Add file → Upload files,
   загрузи файлы из out/ в папку for_gemini/out и нажми Commit changes в эту же ветку.
6. Напиши мне коротко: какие листы получились, какие нет и почему.
Ничего другого в репозитории не меняй. Если Gemini откажется или кончится лимит картинок — остановись и скажи.
```

---

## Промпты

### 1. Пауль — эмоции (`out/paul_emotions.png`, образец `refs/paul.png`)
```
Create a character sheet of the SAME boy as in the attached reference image (Paul, about 5 years old).
Keep his look exactly: same flat vector cartoon style with soft outlines, same round face, brown spiky hair,
green T-shirt with a light stripe, blue shorts, white socks, dark shoes, same proportions and colors.
Grid of 4 columns x 2 rows, 8 full-body poses, all the same size, every pose complete from hair to shoes,
clear white space between poses (they must not touch). Poses face the viewer or slightly to the right.
Row 1: 1) angry: eyebrows down, pouting, fists down at his sides. 2) sad and crying: head down, mouth corners down, tears on cheeks.
3) pulling something toward himself with both hands (hands empty, as if holding a stick). 4) giving: one arm stretched forward, palm up.
Row 2: 5) shy, saying sorry: head tilted, one hand rubbing the back of his head. 6) laughing loudly, mouth wide open.
7) standing with his back to the viewer. 8) frozen in a funny pose on one leg, arms out to the sides.
Pure white background (#FFFFFF), no ground shadows, no props, no scenery, no text, no labels, no numbers.
```

### 2. Изабель — эмоции (`out/isabel_emotions.png`, образец `refs/isabel.png`)
```
Create a character sheet of the SAME girl as in the attached reference image (Isabel, about 5 years old).
Keep her look exactly: same flat vector cartoon style, same face, same dark curly hair with the yellow hair clip,
same yellow dress with white dots, same shoes, same proportions and colors.
Grid of 5 columns x 2 rows, 10 full-body poses, all the same size, every pose complete from hair to shoes,
clear white space between poses (they must not touch). Poses face the viewer or slightly to the right.
Row 1: 1) angry: eyebrows down, pouting, fists down. 2) sad and crying: head down, tears on cheeks. 3) pulling something toward herself with both hands (hands empty).
4) giving: one arm stretched forward, palm up. 5) shy, saying sorry: head tilted, hands folded in front.
Row 2: 6) laughing loudly, mouth wide open. 7) standing with her back to the viewer. 8) frozen on one leg, arms out to the sides.
9) arms crossed on her chest, head turned away, offended. 10) scared: hands near her face, eyes wide.
Pure white background (#FFFFFF), no ground shadows, no props, no scenery, no text, no labels, no numbers.
```

### 3. Пауль и Изабель — зима (`out/kids_winter.png`, образцы `refs/paul.png` и `refs/isabel.png`)
```
Use the two attached reference images: the boy Paul and the girl Isabel (both about 5 years old).
Draw them in the SAME flat vector cartoon style, same faces, hair and proportions, now dressed for a snowy winter day:
Paul: blue puffer jacket, red knitted hat, green scarf, dark winter trousers, brown boots, red mittens.
Isabel: yellow puffer jacket, purple knitted hat with a pompom (her dark curls visible), pink scarf, dark leggings, purple boots, purple mittens.
Grid of 4 columns x 2 rows, all figures the same size, complete from hat to boots, white space between them (they must not touch).
Row 1 (Paul): 1) standing, smiling. 2) talking, one hand raised. 3) waving. 4) walking to the right, side view.
Row 2 (Isabel): 5) standing, smiling. 6) talking, one hand raised. 7) waving. 8) walking to the right, side view.
Pure white background (#FFFFFF), no snow, no ground shadows, no props, no text, no labels, no numbers.
```

### 4. Эмили — эмоции в садике (`out/emily_emotions.png`, образец `refs/emily_shoes.png`)
```
Create a character sheet of the SAME girl as in the attached reference image (Emily, 5 years old).
Draw strictly from the reference: same face, same strawberry-blonde hair in two ponytails, same pink T-shirt, grey leggings,
same shoes, same proportions and the same soft cartoon rendering style. Do not change her appearance.
Grid of 4 columns x 2 rows, 8 full-body poses, same size, complete from hair to shoes, white space between them (they must not touch).
Poses face the viewer or slightly to the right.
Row 1: 1) "Stop!": one arm stretched straight forward, palm toward the viewer, serious firm face (not angry).
2) hands on hips, serious face ("No! That's mine!"). 3) saying sorry: head slightly down, hands folded in front.
4) sad, crying: head down, tears on cheeks.
Row 2: 5) holding a thin stick upright in her right hand (only the stick). 6) frozen in a ballet pose on one leg.
7) thinking: finger on her chin, looking up. 8) hugging herself / cold: arms wrapped around her body.
Pure white background (#FFFFFF), no ground shadows, no props except the stick in pose 5, no scenery, no text, no labels, no numbers.
```

### 5. Эмили — зима (`out/emily_winter.png`, образец `refs/emily_jacket.png`)
```
Create a character sheet of the SAME girl as in the attached reference image (Emily, 5 years old) in her outdoor clothes.
Draw strictly from the reference: same face, same hair in two ponytails, same jacket, trousers and boots, same colors,
same proportions and the same soft cartoon rendering style. Add a pink knitted hat with a pompom (ponytails visible below it),
a light-pink scarf and pink mittens — identical in every pose.
Grid of 4 columns x 2 rows, 8 full-body poses, same size, complete from hat to boots, white space between them (they must not touch).
Row 1: 1) standing, smiling, arms relaxed. 2) talking, one hand raised. 3) waving. 4) walking to the right, side view.
Row 2: 5) running to the right. 6) jumping for joy, arms up. 7) "Stop!": one arm straight forward, palm to the viewer, serious face.
8) sitting on the ground, legs forward, facing right (as if sitting on a sledge).
Pure white background (#FFFFFF), no snow, no ground shadows, no props, no scenery, no text, no labels, no numbers.
```

### 6. Хайке — улица (`out/heike_outdoor.png`, образец `refs/heike.png`)
```
Create a character sheet of the SAME woman as in the attached reference image (Heike, a kindergarten teacher).
Keep her look exactly: same flat vector cartoon style, same round face with round dark glasses, same brown hair in a bun, same proportions.
She is dressed for outside in winter: long light-green winter coat, blue scarf, grey knitted ear warmer headband (her bun stays visible), dark trousers, brown boots.
Grid of 4 columns x 1 row, 4 full-body poses, same size, complete from hat to boots, white space between them.
1) standing, friendly smile. 2) talking, one hand raised. 3) waving. 4) crouching down to a child's height, one hand held out.
Pure white background (#FFFFFF), no ground shadows, no props, no scenery, no text, no labels, no numbers.
```

### 7. Абиха — зима (`out/abiha_winter.png`, образец `refs/abiha_sheet.jpg`)
```
Draw a new character sheet of the SAME girl as in the attached reference image (Abiha).
Draw strictly from the attached reference. Do not change her appearance: same face, same brown eyes,
same skin tone, same dark-brown wavy hair, same proportions and the same soft cartoon style and rendering as the reference sheet.
Outfit for every pose: the winter outfit from the bottom row of the reference (8th figure from the left):
pink puffer jacket, pink knitted beanie with a pompom, a little dark-brown hair visible under the beanie,
blue jeans, pink winter boots. Keep this outfit identical in all 8 poses.
Layout: a grid of 4 columns x 2 rows, 8 full-body poses, all the same height scale (she is 5 years old,
same size as in the reference). Every pose is complete from the top of the beanie to the soles of the boots.
The poses do NOT touch or overlap each other; leave clear white space between them.
Row 1: 1) standing, facing the viewer, arms relaxed down at her sides, friendly smile. 2) waving with one hand raised, happy.
3) running to the right (side view, 3/4), one leg lifted, arms swinging. 4) jumping for joy, both arms up, mouth open laughing.
Row 2: 5) sitting on the ground with legs stretched forward, hands beside her, facing right (as if on a sledge).
6) pushing forward with both arms straight out in front of her, leaning forward, facing right.
7) squatting, one hand reaching down to the ground, facing the viewer, hands empty. 8) walking to the right, side view, calm step.
Pure flat white background (#FFFFFF), no shadows on the ground, no props, no scenery, no frames, no text, no labels, no numbers.
```

## Что сделает Claude, когда листы появятся
Нарежет листы (белый фон убирается автоматически), положит позы в `assets/img/` с ключами вида `paul_angry`, `isabel_cry`,
`emily_stopp`, `paul_idle_win`, `abiha_idle_out`…, и заменит заглушки в уровнях 24–54 (слёзы кодом → настоящая поза).
