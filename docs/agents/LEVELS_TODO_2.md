# Уровни 55–60 (19.12, вторая волна) — задания для помощников

Общие правила: `docs/agents/BRIEF.md` и `docs/agents/NEWLEVEL.md` (путь `/home/user/Emily-game` там старый — у нас `/Users/igorbaliner/Projects/Emily-game`).
Сервер для проверок: **http://localhost:8766/** (8765 занят чужим проектом). Автопроход: `BASE=http://localhost:8766/ DEV=1 SPEED=3 W=844 H=390 SNAPS=… node tools/autoplay.js 55`.
Образцы новых уровней: l43–l54 (особенно l46 и l47 — зимние, l52 — в группе, l45 — с POSE-таблицей).

## Картинки героев (art/talk_img.json)
- Эмоции в комнатной одежде: `paul_/isabel_{angry,cry,pull,give,sorry,laugh,back,freeze}`, `isabel_{offended,scared}`,
  `emily_{stopp,hips,sorry,cry,stick,ballet,think,cold}_shoes` (+ `emily_cry/sorry/think` без суффикса).
- Зимний наряд `outfit: 'win'`: `emily_*_win` (idle, blink, mouth1, mouth2, talk, wave, walk, run, jump, stopp, sit), `paul_/isabel_{idle,talk,wave,walk}_win`,
  `sommer_{idle,talk,wave,crouch}_win` (Хайке в пальто). Абиха зимой — `outfit: 'out'` (idle, wave, run, jump, sit, push, crouch, walk, blink, mouth1, mouth2).
- **Скоро появятся** (главный сейчас делает их в Gemini; проверяй `art/talk_img.json`, бери, если есть, иначе заглушка `/*STUB*/`):
  `paul_{angry,cry,sorry,laugh,sit}_win`, `isabel_{angry,laugh,sorry,throw,sit}_win`, `emily_{hurt,sorry,hips,cry,give,cold,reach,laugh}_win`,
  `emily_{give,sad,laugh,walk,crouch,reach,comfort}_shoes`, `abiha_{cry,sad,sorry,offended}`, `abiha_{cold,cry,sorry,angry}_out`,
  `sommer_{warn,sweep,crouch,back,lift,clap,give,think}`, `paul_{carry,walk,sit,crouch}`, `isabel_{press,walk,sit,crouch}`,
  `emily_{cry,sorry,stopp,hips,give,think}_out`.
- Ключи поз — в одной таблице `const POSE = {…}` вверху скрипта (как в l45, l52), заглушки помечать `/*STUB: какая поза нужна*/`.
- Новых персонажей из картинок нет. Взрослые «прохожие» (водитель автобуса, бабушка) — только кодом (`personSVG` из js/scenes.js или свой SVG), без голоса или голосом ведущей.

## 55 «Vögel füttern» — кормим птиц зимой (сад садика, снег)
Эмили, Абиха (out), Пауль и Изабель (win), Хайке (win). Строим кормушку: насыпаем зёрна (нажатия), вешаем Meisenknödel. Птицы по названиям:
«die Meise», «der Spatz», «die Amsel», «das Rotkehlchen» — найти нужную («Ich sehe eine Meise!»), считаем птиц до 8.
Правило: тихо и не двигаться, иначе улетят — шёпот `T.soft` («Psst! Ganz leise.»). Неправа Эмили: побежала — птицы улетели → «Oh, das war zu schnell. Jetzt bin ich leise.»
Конфликт: Пауль хочет кинуть снежок в птиц → шаг 1 «Paul, bitte nicht! Die Vögel haben Angst.» → шаг 2 (T.firm) «Nein! Lass die Vögel in Ruhe!» → «Okay…» →
пригласить: «Willst du auch Futter streuen?». Финал: птицы едят, Хайке хвалит.

## 56 «Eislaufen» — каток в парке (поход садика)
Эмили, Абиха (out), Изабель и Пауль (win), Хайке (win). Попросить помочь: «Heike, kannst du mir bitte die Schlittschuhe zumachen?».
Помощник-пингвин (Laufhilfe) один, хотят Эмили и Изабель → договориться: «Erst du, dann ich. Eine Runde!». Считаем круги (Runden) 1–3.
Абиха падает (сидит) → «Komm, ich helfe dir! Halt dich an mir fest!». Пауль носится и задевает → «Paul, fahr bitte langsam!» (шаг 2: «Langsam! Hier sind kleine Kinder.»).
Неправа Эмили: проехала по чужой дорожке / толкнула пингвина → «Entschuldigung! Alles okay?». Финал: «Ich kann schon allein fahren!» (гордость). Скольжение — T.glide и поза walk.

## 57 «Fasching» — карнавал в группе (февраль)
Эмили, Абиха, Пауль, Изабель, Хайке (в комнате). Выбираем костюм по описанию (Krone, Piratenhut, Feuerwehrhelm, Katzenohren — рисуем кодом поверх головы,
как одежду в l43): «Ich bin eine Katze! Miau!». Серпантин (Luftschlangen) по цветам, полонез — нажимаем детей по порядку, считаем Krapfen (Berliner) до 6 и делим.
Конфликт 1: Пауль в страшной маске рычит, Изабель боится (`isabel_scared`) → «Paul, Isabel hat Angst. Nimm bitte die Maske ab.» → Пауль снимает, извиняется.
Конфликт 2: Пауль смеётся над костюмом Эмили («Katzen sind doof!») → шаг 2: «Das ist nicht nett. Ich finde mein Kostüm schön.» Финал: танец, «Fasching ist toll!».

## 58 «Ich bin krank» — Эмили простудилась (дома, с Марком и Тео)
Дома (как уровни 1, 9, 28). Взрослых в кадре нет — ведущая говорит за маму. Градусник: считаем до 10 (табличка с цифрами), «Ich habe Halsschmerzen.», «Mir ist kalt.»
Платок и чих: «Ich niese in den Ellenbogen.» Дни недели на календаре: «Heute ist Montag.» → до пятницы (Montag…Freitag).
Конфликт: Марк лезет обниматься и играть → «Mark, nicht so nah. Ich bin krank.» → шаг 2 «Ich will dich nicht anstecken. Später spielen wir!»;
Марк приносит мишку → «Danke, Mark! Das ist lieb.». Тео ложится рядом (считаем подушки/игрушки). Финал: пятница — «Ich bin wieder gesund!».

## 59 «Bücherei» — детская библиотека (поход с Хайке)
Эмили, Абиха, Изабель, Пауль, Хайке. Здесь говорят тихо — `T.soft` («Hier sprechen wir leise.»). Находим книгу по картинке на обложке (Tiere, Autos, Dinos, Prinzessin),
считаем книги до 5. Конфликт: Эмили и Изабель хотят одну книгу → карточки (тянуть / договориться) → «Wollen wir das Buch zusammen anschauen?».
Пауль бегает и шумит → шёпотом-твёрдо «Psst, Paul! Hier ist es leise.». Берём книгу домой: «Ich möchte das Buch ausleihen, bitte.» (Хайке с читательским билетом).
Неправа Эмили: положила книгу не на место → «Oh, das gehört hierhin.». Финал: дома читаем вместе.

## 60 «Bus fahren» — едем на автобусе (Берлин, поход садика)
Эмили, Абиха, Пауль, Изабель, Хайке (в куртках: win/out). Остановка: ждём, считаем автобусы по номерам (номер на табличке — цифры можно), «Unser Bus kommt!».
Правило: «Erst aussteigen lassen!» — Пауль толкается у двери → шаг 1 «Paul, nicht drängeln!» → шаг 2 «Erst aussteigen lassen!».
В автобусе держимся: «Ich halte mich fest.». Бабушка (кодом) стоит → Эмили уступает место: «Möchten Sie sich setzen?» (на «Sie»!) — «Danke, wie nett!».
Считаем остановки до 5, нажимаем кнопку «Stopp»: «Wir müssen hier aussteigen.». Финал: «Danke!» водителю, Хайке хвалит.
