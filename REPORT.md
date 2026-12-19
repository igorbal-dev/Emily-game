# Отчёт: новые уровни (с 2.11)

Пишется после каждого готового уровня. Простым языком.

## Нарезка фраз в старых уровнях — исправлено

На «Лёгком» уровне длинные фразы Эмили повторяет кусочками. Проверил все кусочки (файл `js/chunks.js`, общий для всех уровней) по новым правилам: каждый кусочек должен значить то же, что вся фраза; «nicht» не отрывать от глагола; приставку не отрывать (gib … zurück, mach … kaputt); короткие фразы не делить.

| Уровень | Фраза | Было | Стало |
|---|---|---|---|
| 7 Eisdiele | Ich war zuerst da. Bitte stell dich hinten an. | Ich war … / zuerst da. / Bitte stell dich … / hinten an. | Ich war zuerst da. / Bitte stell dich hinten an. |
| 11 Ballspiel | Ich spiele auch mit! | Ich spiele … / auch mit! | целиком (короткая, «mit» — приставка) |
| 15 Supermarkt | Theo, bleib hier! Wir kommen gleich wieder. | … / Wir kommen … / gleich wieder. | Theo, bleib hier! / Wir kommen gleich wieder. |
| 19 Stopp! | Stopp! Das mag ich nicht! | Stopp! / Das mag ich … / nicht! | Stopp! / Das mag ich nicht! |
| 19 | Nicht schubsen! | Nicht … / schubsen! | целиком |
| 19 | Lass meinen Bruder in Ruhe! Gib den Ball zurück! | 4 кусочка («Gib den Ball …» / «zurück!») | Lass meinen Bruder in Ruhe! / Gib den Ball zurück! |
| 19 | Siehst du? Das ist nicht schön! | … / Das ist … / nicht schön! | Siehst du? / Das ist nicht schön! |
| 19 | Heike! Leon macht meine Burg kaputt! | … / Leon macht … / meine Burg kaputt! | Heike! / Leon macht meine Burg kaputt! |
| 19 | Okay. Aber mach das nicht mehr! | … / Aber mach das … / nicht mehr! | Okay. / Aber mach das nicht mehr! |
| 20 | Nein! Ich bin nicht blöd. Das ist nicht nett! | Nein! Ich bin … / nicht blöd. / Das ist … / nicht nett! | Nein! / Ich bin nicht blöd. / Das ist nicht nett! |
| 20 | Nein, jetzt nicht. | Nein … / jetzt nicht. | целиком |
| 22 | Haha! Jetzt bin ich dran! | Haha! / Jetzt bin ich … / dran! | Haha! / Jetzt bin ich dran! |

Кусочки на всех уровнях, кроме 2, говорит немецкий голос телефона (так было и раньше), поэтому переозвучивать ничего не нужно. Уровень 2 (кусочки записаны) — там ошибок не было.

## Уровень 24 «Sankt Martin» — готов (озвучка: Chatterbox)

**Где:** садик днём (мастерим фонарики) → двор садика вечером (шествие с фонариками).
**Что происходит:**
1. Хайке раздаёт фонарики — Эмили сама выбирает цвет (красный, жёлтый, синий, зелёный — название совпадает с цветом) и говорит «Ich möchte die gelbe Laterne!».
2. **Конфликт:** Пауль хватает фонарик Эмили. Шаг 1 — вежливо: «Paul, gib mir bitte meine Laterne zurück.» — Пауль: «Nein! Die ist jetzt meine!». Шаг 2 — твёрже и громче: «Nein! Das ist meine Laterne!» — пока Эмили говорит, Пауль отступает тем дальше, чем громче её голос; если тихо — «Lauter! Sag es mit fester Stimme!». Пауль отдаёт фонарик.
3. Оказалось, фонарик Пауля порван. Две картинки: посмеяться (мягко: «Auslachen ist nicht nett») или позвать с собой. Эмили: «Paul, komm! Wir gehen zusammen.», Пауль: «Entschuldigung», Эмили: «Schon gut. Wieder Freunde?» — мирятся.
4. Вечер: зажигаем 5 фонариков по одному (считаем до 5), идём шествием под свою тихую мелодию, Эмили говорит народный стишок «Laterne, Laterne, Sonne, Mond und Sterne!», находим луну, считаем 3 звезды.
5. Две булочки Weckmann на четверых детей — ломаем пополам («Wir teilen! Jeder bekommt eine Hälfte.»), раздаём и считаем 4 половинки. Как Святой Мартин — поделились.

**Лестница:** до шага 2. **Счёт:** 1–5, 1–3, 2 → 4 половинки.
**Кусочки (Лёгкий):** «Paul, komm! | Wir gehen zusammen.», «Schon gut. | Wieder Freunde?», «Nein! | Das ist meine Laterne!», «Laterne, Laterne, … | Sonne, Mond und Sterne!», «Wir teilen! | Jeder bekommt eine Hälfte.»
**Заглушки картинок:** Пауль грустный = стоит + слёзы; фонарики нарисованы кодом и «висят» у руки. Задание на позы — `for_chatgpt/CONFLICT_POSES.md`. **19.12:** грустный Пауль — настоящая поза «плачет» (Gemini).

## Уровень 25 «Ochs am Berg» — готов

**Где:** сад садика, большое осеннее дерево, линия старта мелом.
**Что происходит:**
1. Кто водит? Абиха: «Wer fängt an?». Эмили говорит народную считалку «Ene, mene, muh, und raus bist du!», палец бегает по детям — водит Пауль.
2. Пауль у дерева говорит «Eins, zwei, drei – Ochs am Berg!». **Пока он говорит — нажимаем на Эмили**, она делает шаг и сама считает шаги (1…6). Пауль обернулся — нажимать нельзя, иначе «Ich habe dich gesehen! Zurück zum Start!» (мягко: после 8 кругов Эмили всё равно доходит).
3. **Неправа Эмили:** во втором круге она качнулась сама, Пауль: «Du hast dich bewegt! Zurück zum Start!» — Эмили честно: «Stimmt. Entschuldigung.» и идёт на старт.
4. Дошла — «Angeschlagen! Jetzt bin ich dran!». Теперь водит Эмили: сама говорит спруч, оборачивается. Изабель шевельнулась — находим её нажатием, Эмили: «Isabel, du hast dich bewegt! Zurück zum Start!» — Изабель: «Gar nicht!» — **шаг 2**, громче: «Doch! Ich habe es gesehen.» — Изабель уходит на старт. Абиха добегает и «осаливает» Эмили, все смеются.

**Лестница:** шаг 2 (спор о правилах). **Счёт:** шаги 1–6.
**Кусочки:** «Ene, mene, muh, … | und raus bist du!», «Eins, zwei, drei … | Ochs am Berg!», «Isabel, … | du hast dich bewegt! | Zurück zum Start!», «Doch! | Ich habe es gesehen.», «Stimmt. Entschuldigung.» — целиком.
**Заглушки:** водящий стоит «к дереву» без отдельной картинки «спиной» (в задании ChatGPT — поза stand_back). **19.12:** водящий Пауль — настоящая поза «спиной» (Gemini).

## Уровень 26 «Kreide» — готов (вся лестница до шага 4)

**Где:** двор садика, асфальт, коробка мелков.
**Что происходит:**
1. Эмили рисует солнце: выбираем жёлтый мелок (другой цвет — «Nicht diese Farbe. Die Sonne ist gelb!»), «Die Sonne ist gelb.», 5 лучей — считаем.
2. **Конфликт до конца лестницы.** Пауль забирает розовый мелок.
   - Шаг 1: «Paul, das ist meine Kreide. Gib sie mir bitte zurück.» — «Ich brauche sie aber!»
   - Шаг 2 (громче): «Nein! Frag bitte zuerst!» — «Pff!» — и он прыгает прямо по рисунку, солнце размазывается.
   - Шаг 3 (ладонь вперёд, ещё громче): «Stopp! Hör auf! Ich will das nicht!» — Пауль хихикает и прыгает дальше.
   - Что делать? Три картинки: толкнуть («Nein! Emily schubst nicht. Die Hände bleiben bei dir.»), плакать («Weinen hilft nicht. Tu etwas!»), позвать Хайке — верно.
   - Шаг 4: «Heike, Paul macht mein Bild kaputt!» — Хайке: «Frag Emily, ob du mitmalen darfst.» — Пауль: «Entschuldigung. Darf ich mitmalen?» — Эмили: «Ja! Du kannst die blaue Kreide haben.» Мелок возвращается, солнце снова яркое.
3. **Неправа Эмили:** её зелёный мелок сломан, она просто берёт мелок Изабель — «Hey! Das ist meine Kreide!». Картинки: убежать с мелком (нечестно) / спросить. «Entschuldigung. Darf ich die grüne Kreide haben?» — «Ja, klar! Hier.»
4. Рисуем цветок: стебель и 6 лепестков (считаем). Абиха: «Darf ich auch mitmalen?» — «Klar! Wir malen alle zusammen.»

**Счёт:** 5 лучей, 6 лепестков.
**Кусочки:** «Stopp! | Hör auf! | Ich will das nicht!» («nicht» вместе с «will»), «Heike, … | Paul macht mein Bild kaputt!» («kaputt» не отрываем), «Nein! | Frag bitte zuerst!», «Entschuldigung. | Darf ich … | die grüne Kreide haben?»

## Уровень 27 «Stopptanz» — готов

**Где:** зал для движения в садике (шведская стенка, флажки, скамейка).
**Что происходит:**
1. Хайке объясняет правило: музыка играет — танцуем, музыка стоп — стоим как статуя. Музыка своя (простая мелодия кодом, не чужая песня).
2. Эмили — ди-джей: жмёт на красную кнопку (музыка), ещё раз — тишина. Кто шевельнулся? Находим Пауля. «Paul, du hast dich bewegt! Du bist raus.» — «Das gilt nicht! Die Musik war noch an!» — **шаг 2**, громче: «Doch! Die Musik war aus. Das ist die Regel.» Пауль садится на скамейку. Сколько детей ещё танцуют? (выбор числа — 3)
3. По очереди: теперь музыку включает Пауль, Эмили танцует.
4. **Принять извинение:** Изабель в танце случайно толкнула Эмили — «Oh! Entschuldigung, Emily!» — Эмили: «Schon gut!»
5. **Попросить прощения (неправа Эмили):** Эмили наступила Абихе на ногу — «Aua!» — «Entschuldigung, Abiha! Tut es weh?» — «Nein, schon gut.»
6. Абиха засмеялась и выбыла — сколько осталось (2). Эмили и Изабель победили, Эмили делает пируэт.

**Лестница:** шаг 2. **Счёт:** сколько детей осталось (3, 2).
**Кусочки:** «Doch! | Die Musik war aus. | Das ist die Regel.», «Paul, … | du hast dich bewegt! | Du bist raus.», «Entschuldigung, Abiha! | Tut es weh?», «Schon gut!» — целиком.

## Уровень 28 «Memory mit Mark» — готов

**Где:** дома, ковёр в комнате, Тео лежит у дивана.
**Что происходит:**
1. Настоящая игра Memory: 12 карточек (6 пар: Тео, мяч, яблоко, солнце, машинка, звезда). Эмили: «Ich bin dran!» — открываем по две, ищем пары. Пара уходит в стопку Эмили.
2. **Конфликт с братом (до шага 3):** приходит Марк и хватает карточки («Meins!»), они разлетаются и перемешиваются.
   - Шаг 1: «Mark, bitte nicht die Karten nehmen.» — не помогает.
   - Шаг 2 (громче): «Nein, Mark! Das ist mein Spiel.» — снова хватает.
   - Шаг 3 (ладонь): «Stopp, Mark! Hör auf!» — Марк останавливается и грустит: «Mark auch!»
   - Картинки: прогнать Марка / играть вместе. Эмили: «Komm, Mark. Wir spielen zusammen.»
3. Дальше по очереди: «Jetzt bist du dran, Mark!» — Марк сам открывает карточки и тоже находит пары.
4. В конце нажимаем на стопки и считаем пары Эмили и Марка, кто больше; «Toll gemacht, Mark!»

**Лестница:** до шага 3 (взрослый не нужен — малыш останавливается). **Счёт:** пары, сравнение.
**Кусочки:** «Mark, … | bitte nicht die Karten nehmen.» («nicht» вместе с «nehmen»), «Nein, Mark! | Das ist mein Spiel.», «Stopp, Mark! | Hör auf!», «Komm, Mark. | Wir spielen zusammen.», «Ich bin dran!» — целиком.

## Уровень 29 «Seilspringen» — готов

**Где:** двор садика (тот же асфальт, что в «Kreide» — фон теперь общий, `drawYard` в `js/scenes.js`).
**Что происходит:**
1. Эмили и Абиха крутят скакалку, Изабель прыгает. Эмили говорит народную считалку «Teddybär, Teddybär, dreh dich um!» — Изабель кружится.
2. Считаем прыжки Изабель (Эмили считает вслух до 7), на восьмом она запуталась. Изабель хвастается: «Ich habe zwanzig geschafft!» — выбираем число, сколько было на самом деле (7). «Nein, das stimmt nicht. Es waren sieben.» — «Doch! Zwanzig!» — **шаг 2**, громче: «Nein! Ich habe mitgezählt. Es waren sieben.» — «Okay … sieben.»
3. **Дразнилка:** «Jetzt möchte ich springen!» — «Du bist zu klein! Du kannst das nicht!» — «Doch! Ich kann das!» — «Hihi! Nein, kannst du nicht!» — **шаг 2**: «Hör auf! Das ist nicht nett. Ich will es probieren!»
4. Эмили прыгает сама: верёвка крутится, когда она внизу — Эмили светится, нажимаем — прыжок (5 прыжков, считаем). Не успела — ничего страшного, верёвка просто идёт дальше.
5. Изабель: «Wow! Du kannst das ja wirklich! Entschuldigung, Emily.» — «Schon gut. Wieder Freunde?» — «Ja!»

**Лестница:** шаг 2 (два раза). **Счёт:** 1–7, выбор числа, 1–5.
**Кусочки:** «Teddybär, Teddybär, … | dreh dich um!» (приставка «um» с глаголом), «Hör auf! | Das ist nicht nett. | Ich will es probieren!», «Nein! | Ich habe mitgezählt. | Es waren sieben.», «Doch! Ich kann das!» — целиком.

## Уровень 30 «Arzt spielen» — готов

**Где:** уголок ролевых игр в группе (табличка с красным крестом, кушетка).
**Что происходит:**
1. Стетоскоп один. **Неправа Эмили:** она быстро хватает его, а Абиха хотела первой — «Hey! Ich wollte das Stethoskop zuerst haben!». Картинки: оставить себе / отдать. «Entschuldigung. Du kannst zuerst.»
2. Абиха — врач: «Wo tut es weh?» — «Mein Bauch tut weh.» Абиха слушает сердце: нажимаем на сердечко 5 раз и считаем удары. «Alles gut! Du bist gesund.»
3. Меняемся ролями: «Jetzt tauschen wir! Jetzt bin ich die Ärztin.»
4. Пауль: «Aua! Frau Doktor!» — Эмили сама спрашивает «Wo tut es weh?» — «Mein Knie tut weh.» — нажимаем Паулю на коленку, пластырь.
5. **Договориться:** Изабель тоже хочет быть врачом: «Gib mir den Koffer!» — Эмили: «Wir können tauschen. Erst ich, dann du.» — лечим Изабель голову (нажать на голову, холодный компресс), потом Эмили сама отдаёт чемоданчик: «Jetzt bist du dran. Hier, bitte!»

**Лестница:** шаг 1 хватило (договорились словами). **Счёт:** 5 ударов сердца. **Новые слова:** Bauch, Knie, Kopf, Ärztin, tauschen.
**Кусочки:** «Entschuldigung. | Du kannst zuerst.», «Wir können tauschen. | Erst ich, … | dann du.», «Jetzt tauschen wir! | Jetzt bin ich … | die Ärztin.» (артикль со словом), «Mein Bauch tut weh.» и «Wo tut es weh?» — целиком.

## Уровень 31 «Stille Post» — готов

**Где:** утренний круг в группе садика.
**Новое в игре:** здесь надо говорить **тихо**. Микрофон проверяет, что Эмили шепчет: если громко — «Psst! Leiser! Du musst flüstern!» и ещё раз (мягко, после 4 попыток игра идёт дальше). Это общий код `T.soft` в `js/firm.js`.
**Что происходит:**
1. Считаем детей в кругу (4). Хайке объясняет правило.
2. Слово идёт по кругу: Хайке → Абиха → Эмили; Эмили шепчет Паулю «Theo mag Kekse.», а Изабель в конце говорит вслух «Theo mag Hexe!» — все смеются.
3. **Конфликт:** во втором круге Пауль выкрикивает слово: «DIE KATZE SCHLÄFT!» — Абиха: «Oh nein! Jetzt wissen es alle!». Шаг 1: «Psst, Paul! Du musst flüstern.» — «Aber laut ist lustiger!» — **шаг 2**, твёрдо: «Nein, Paul. Bei Stiller Post flüstert man. Das ist die Regel.» — «Okay, ich flüstere.»
4. Третий круг: «Der Mond ist gelb.» доходит правильно — «Richtig! Diesmal hat es geklappt!»

**Лестница:** шаг 2. **Счёт:** дети в кругу (4).
**Кусочки:** «Psst, Paul! | Du musst flüstern.», «Nein, Paul. | Bei Stiller Post … | flüstert man. | Das ist die Regel.», короткие фразы-слова («Theo mag Kekse.») — целиком.

## Уровень 32 «Ich sehe was, was du nicht siehst» — готов

**Где:** группа садика: на ковре и полке 8 вещей — красные (мяч, яблоко), синие (стул, машинка), жёлтые (утка, банан), зелёные (лягушка, лист). Цвет на экране = цвет в словах.
**Что происходит:**
1. Пауль: «Ich sehe was, was du nicht siehst, und das ist rot!» — нажимаем на красную вещь (не красная — «Das ist nicht rot. Schau genau!»), Эмили спрашивает «Ist es der Ball?» — «Nein!», «Ist es der Apfel?»
2. **Пауль жульничает:** «Nein! Es ist der Stuhl!» — а стул синий. Шаг 1: «Paul, der Stuhl ist nicht rot. Das gilt nicht!» — «Doch! Der Stuhl!» — **шаг 2**, громче: «Nein! Du hast geschummelt. Der Stuhl ist blau.» — Пауль признаётся: «Okay … es war der Apfel. Entschuldigung.»
3. Считаем красные вещи (2).
4. Загадывает Эмили: сама выбирает жёлтую или зелёную вещь и говорит «Ich sehe was, was du nicht siehst, und das ist gelb/grün!». Пауль сначала ошибается — «Nein, das ist es nicht.», потом угадывает — «Ja, richtig! Jetzt bist du dran.»

**Лестница:** шаг 2. **Счёт:** 2 красные вещи.
**Кусочки:** «Paul, … | der Stuhl ist nicht rot. | Das gilt nicht!», «Nein! | Du hast geschummelt. | Der Stuhl ist blau.», «Nein, … | das ist es nicht.» («nicht» с глаголом), «Ich sehe was, … | was du nicht siehst, … | und das ist gelb!»

## Уровень 33 «Himmel und Hölle» — готов

**Где:** двор садика, на асфальте мелом нарисованы классики (клетки 1–8).
**Что происходит:**
1. Абиха: «Wer fängt an? Macht Schnick Schnack Schnuck!» — Эмили говорит «Schnick, Schnack, Schnuck!» и сама выбирает руку: ножницы, камень или бумагу. Эмили выигрывает и начинает.
2. **Влезла без очереди (до шага 3, без взрослого):** Изабель встаёт первой: «Ich fange an! Ich bin schneller!»
   - Шаг 1: «Isabel, ich bin dran. Ich habe gewonnen.» — «Egal!»
   - Шаг 2 (громче): «Nein! Du hast verloren. Stell dich hinten an.» — «Aber ich will zuerst!»
   - Шаг 3 (ладонь): «Stopp, Isabel! Das ist nicht fair!» — «Okay … Entschuldigung. Du bist dran.»
3. Эмили прыгает: нажимаем на клетки по порядку, Эмили считает 1…6. **Неправа Эмили:** на шестой наступила на линию — «Du bist auf die Linie getreten!» — честно: «Stimmt. Jetzt bist du dran.»
4. Прыгает Изабель, Эмили считает до 8. Изабель: «Danke, Emily! Du spielst fair.» Абиха просится — «Klar! Du bist nach Isabel dran.»

**Лестница:** до шага 3 (без взрослого). **Счёт:** 1–8.
**Кусочки:** «Nein! | Du hast verloren. | Stell dich hinten an.» («an» не отрываем), «Stopp, Isabel! | Das ist nicht fair!» («nicht» вместе), «Stimmt. | Jetzt bist du dran.», «Schnick, Schnack, Schnuck!» — целиком.

## Уровень 34 «Mama, Papa, Kind» — готов

**Где:** кукольный уголок в садике (игрушечная плита, стол, кукла).
**Что происходит:**
1. Изабель и Пауль играют в «маму, папу и ребёнка». Эмили: «Darf ich mitspielen?» — **«Nein! Du darfst nicht mitspielen!»**
2. Лестница:
   - Шаг 1: «Bitte! Ich kann das Baby sein.» — «Nein! Wir haben schon ein Baby. Die Puppe!»
   - Шаг 2 (громче): «Das ist nicht nett. Ich will auch mitspielen!» — «Trotzdem nein!»
   - Что делать? Картинки: уронить куклу (нет), плакать (нет), позвать Хайке.
   - Шаг 4: «Heike, Isabel sagt, ich darf nicht mitspielen.» — Хайке: «Bei uns dürfen alle mitspielen. Emily kann die große Schwester sein.»
3. Играем: «Danke! Was kochen wir?» — суп. Накрываем стол: считаем 4 тарелки (мама, папа, сестра, малыш), «Guten Appetit!»
4. **Теперь Эмили на месте Изабель:** Абиха просится «Darf ich auch mitspielen?» — Эмили сама говорит «Ja, klar! Du kannst die Oma sein!». Ещё тарелка — сколько теперь (5). Изабель: «Entschuldigung, Emily. Mit dir ist es viel lustiger.» — «Schon gut. Wieder Freunde?»

**Лестница:** шаги 1, 2 и 4 (взрослый). **Счёт:** 4, потом 5 тарелок.
**Кусочки:** «Heike, … | Isabel sagt, … | ich darf nicht mitspielen.» («nicht» вместе с «mitspielen»), «Das ist nicht nett. | Ich will auch mitspielen!», «Darf ich mitspielen?» и «Guten Appetit!» — целиком.

## Уровень 35 «Kastanien und Blätter» — готов

**Где:** осенний парк, прогулка садика (Хайке, Абиха, Изабель, Пауль). Ноябрь — Эмили в куртке.
**Что происходит:**
1. Собираем каштаны в ведёрко: нажимаем на каждый, считаем до 8.
2. Эмили находит огромный каштан — **Пауль его отбирает**: «Die gehört jetzt mir!» Шаг 1: «Paul, die habe ich gefunden. Gib sie mir bitte zurück.» — «Ich habe sie aber jetzt!» — **шаг 2**: «Nein! Das ist meine Kastanie. Gib sie zurück!» — отдаёт. Потом Эмили по-доброму: «Komm, wir suchen zusammen eine für dich!» — находим Паулю большой каштан.
3. Листья: красные, жёлтые, коричневые — нажимаем лист нужного цвета, «Das Blatt ist rot / gelb / braun.»
4. **Неправа Эмили:** она с разбега прыгает в кучу листьев, которую сложил Пауль, — куча рассыпалась, Пауль плачет. Картинки: засмеяться и убежать / помочь. «Entschuldigung! Ich helfe dir. Wir bauen ihn zusammen wieder auf.» — собираем кучу (5 нажатий, счёт), потом прыгают в неё вместе.

**Лестница:** шаг 2. **Счёт:** 8 каштанов, 5. **Цвета:** rot, gelb, braun.
**Кусочки:** «Nein! | Das ist meine Kastanie. | Gib sie zurück!» («zurück» с глаголом), «Entschuldigung! | Ich helfe dir. | Wir bauen ihn zusammen wieder auf.» («auf» не отрываем — длинный кусок целиком).

## Уровень 36 «Würfelspiel» — готов

**Где:** стол в группе, настольная игра: дорожка из 12 кружков к домику, кубик, две фишки.
**Новое:** учимся **проигрывать и выигрывать** по-доброму.
**Что происходит:**
1. Пауль: «Du darfst anfangen, Emily!» Эмили нажимает на кубик, выбираем, сколько точек (из трёх чисел), Эмили говорит «Ich habe eine Vier!», фишка шагает — считаем шаги. «Jetzt bist du dran, Paul!» — Пауль бросает сам.
2. Первый раунд выигрывает Пауль и дразнится: «Ich habe gewonnen! Ätsch, du hast verloren!» Эмили грустно. Картинки: сбросить игру со стола (нет), плакать (нет), сказать «Gut gespielt!» (да).
3. Эмили: «Schade! Aber gut gespielt, Paul.» и — шаг 1 — «Paul, Ätsch sagt man nicht. Das ist nicht nett.» — «Stimmt. Entschuldigung. Du hast auch gut gespielt!» — «Noch mal? Nächstes Mal gewinne ich!»
4. Второй раунд: Эмили выбрасывает шестёрку и выигрывает — и сама хвалит: «Juhu! Und du hast auch gut gespielt, Paul.»

**Лестница:** шаг 1 (вежливо остановить «Ätsch»). **Счёт:** точки на кубике 2–6, шаги фишки.
**Кусочки:** «Paul, … | Ätsch sagt man nicht. | Das ist nicht nett.» (оба «nicht» со своими глаголами), «Schade! | Aber gut gespielt, … | Paul.», «Ich habe eine Vier!» — целиком.

## Уровень 37 «Kuscheltiertag» — готов

**Где:** утренний круг в группе, у каждого мягкая игрушка (заяц Эмили Лулу, мишка Абихи, кошка Изабель, динозавр Пауля).
**Новое:** Эмили **говорит перед всей группой** — громко и чётко (та же проверка громкости, что на шаге 2, только без обидчика). И учимся: **«нет» — тоже можно**.
**Что происходит:**
1. Хайке: «Wer möchte sein Kuscheltier zeigen? Emily, du?» — «Sag es laut und deutlich!» — Эмили: «Das ist mein Hase. Er heißt Lulu.» Отвечает на вопросы детей: «Lulu ist drei Jahre alt.», «Lulu mag Möhren!»
2. **Дразнилка:** Пауль: «Dein Hase ist doof! Er hat nur ein Ohr!» Шаг 1: «Lulu ist nicht doof. Ich mag ihn.» — «Doch! Doof, doof!» — **шаг 2**: «Hör auf! Das ist gemein.» — «Okay … Entschuldigung. Er ist eigentlich süß.»
3. **Своё «да» и «нет»:** Изабель: «Darf ich Lulu mal halten?» — две картинки, **обе правильные**: «Ja, aber vorsichtig!» (Изабель держит и возвращает) или «Nein, heute nicht. Lulu ist müde.» (Изабель: «Okay. Vielleicht morgen.»). Ведущая: «Beides ist okay.»
4. Считаем игрушки в кругу (4). Эмили сама спрашивает Пауля: «Wie heißt dein Dino?» — «Er heißt Rex! Rrrrr!»

**Лестница:** шаг 2. **Счёт:** 4.
**Кусочки:** «Lulu ist nicht doof. | Ich mag ihn.», «Hör auf! | Das ist gemein.», «Nein, heute nicht. | Lulu ist müde.» («nicht» с отрицанием целиком), «Das ist mein Hase. | Er heißt Lulu.»

## Уровень 38 «Feuer, Wasser, Sturm» — готов

**Где:** сад садика: розовое одеяло, скамейка, большое дерево.
**Что происходит:**
1. Хайке объясняет правило и кричит команды. Остальные дети бегут сами, а Эмили бежит туда, куда нажмёт игрок: «Feuer!» — на одеяло (присесть), «Wasser!» — на скамейку, «Sturm!» — к дереву. Не туда — «Nein, nicht dahin! Hör genau hin!».
2. **Не пускают (до шага 3):** на «Wasser!» Пауль разлёгся на всей скамейке: «Hier ist kein Platz! Geh weg!»
   - Шаг 1: «Paul, mach bitte Platz.» — «Nein! Die Bank ist meine!»
   - Шаг 2 (громче): «Nein, Paul! Die Bank ist für alle. Rutsch bitte rüber!» — «Hihi, nö!»
   - Шаг 3 (ладонь): «Stopp, Paul! Ich will auch auf die Bank!» — «Okay, okay. Hier ist Platz.»
3. Считаем детей на скамейке (4) — места хватило всем.
4. Теперь **Эмили ведёт игру**: сама выбирает картинку-команду и кричит «Feuer!», «Wasser!» или «Sturm!», а дети бегут.

**Лестница:** до шага 3 (без взрослого). **Счёт:** 4.
**Кусочки:** «Nein, Paul! | Die Bank ist für alle. | Rutsch bitte rüber!» («rüber» не отрываем), «Stopp, Paul! | Ich will auch … | auf die Bank!», «Paul, mach bitte Platz.» — целиком.

## Уровень 39 «Kasperletheater» — готов

**Где:** группа садика, ширма кукольного театра с красным занавесом; дети сидят и смотрят.
**Что происходит:**
1. Эмили играет Кашпера (традиционная немецкая кукла): «Hallo, Kinder! Seid ihr alle da?» — дети: «Ja!»
2. Крокодил крадётся за Кашпером, дети кричат: «Kasper, pass auf! Hinter dir!» — Кашпер оборачивается, крокодил прячется: «Wo? Ich sehe kein Krokodil!» (два раза, дети смеются).
3. На третий раз Эмили **громко** кричит: «Weg mit dir, Krokodil!» — чем громче, тем дальше убегает крокодил. «Eine laute Stimme hilft!»
4. **Конфликт и компромисс:** Пауль: «Ich will den Kasper spielen! Gib her!» — шаг 1: «Paul, ich spiele gerade. Du kannst gleich.» — «Nein, jetzt!» — **шаг 2**: «Nein, Paul! Warte bitte. Du kannst das Krokodil spielen!» — Пауль доволен.
5. Второй спектакль: Пауль — крокодил «Rrrrr!», Кашпер: «Hallo, Krokodil! Möchtest du mein Freund sein?» — «Ja! Ich bin ein liebes Krokodil!» Все хлопают — нажимаем на ладошки и считаем до 5.

**Лестница:** шаг 2 + предложить другую роль. **Счёт:** 5 хлопков.
**Кусочки:** «Wo? | Ich sehe kein Krokodil!» («kein» с глаголом), «Nein, Paul! | Warte bitte. | Du kannst das Krokodil spielen!», «Weg mit dir, Krokodil!» — целиком.

## Уровень 40 «Laufrad» — готов

**Где:** двор садика, круговая дорожка мелом, **один** беговел на всех.
**Что происходит:**
1. Эмили катается. Изабель: «Jetzt will ich! Steig ab!» — шаг 1: «Ich fahre gerade. Du kannst gleich.» — «Nein, sofort!» — она тянет руль — **шаг 2**: «Lass los, Isabel! Ich fahre noch.»
2. Эмили придумывает честное правило: «Ich fahre bis zehn. Dann bist du dran.» — «Okay! Ich zähle mit.»
3. Нажимаем на Эмили — каждый круг считаем на один больше (до 10). «Zehn! Jetzt bist du dran, Isabel.»
4. Катается Изабель, Эмили считает до 10. Изабель: «Noch ein bisschen!» — Эмили напоминает договор: «Isabel, wir haben gesagt: bis zehn. Jetzt bin ich wieder dran.» — «Stimmt. Abgemacht ist abgemacht.»
5. Абиха: «Darf ich auch mal?» — «Klar! Du fährst nach mir. Auch bis zehn!»

**Лестница:** шаг 2 + своё правило и договор. **Счёт:** до 10 два раза — счёт здесь нужен по-настоящему, чтобы было честно.
**Кусочки:** «Lass los, Isabel! | Ich fahre noch.» («los» не отрываем), «Ich fahre bis zehn. | Dann bist du dran.», «Isabel, … | wir haben gesagt: … | bis zehn. | Jetzt bin ich wieder dran.»
**Заглушка:** Изабель на беговеле — её обычная картинка и беговел, нарисованный кодом (в задании ChatGPT можно добавить «Изабель на беговеле»).

## Уровень 41 «Musikkreis» — готов

**Где:** музыкальный круг в группе; барабан, погремушка, колокольчик (звуки сделаны кодом).
**Что происходит:**
1. Хайке показывает инструменты, Эмили выбирает и просит: «Ich möchte die Trommel, bitte.» (или Rassel, Glocke).
2. **Ритм:** Хайке стучит 3 раза — Эмили повторяет (нажимаем на инструмент 3 раза, считаем), потом 4 раза.
3. **Своя граница:** Пауль барабанит прямо у уха Эмили. Шаг 1: «Paul, das ist zu laut. Bitte leiser.» — «Aber laut macht Spaß! Bumm, bumm!» — **шаг 2**: «Hör auf! Das tut mir in den Ohren weh.» — «Oh! Entschuldigung. Ich spiele leiser.»
4. Эмили — дирижёр: сама выбирает картинку «громко» или «тихо» и говорит «Jetzt alle laut!» / «Jetzt alle ganz leise!» — дети играют громко или тихо.

**Лестница:** шаг 2. **Счёт:** ритм 3 и 4. **Новое:** просить потише (неприятно — можно сказать).
**Кусочки:** «Paul, … | das ist zu laut. | Bitte leiser.», «Hör auf! | Das tut mir … | in den Ohren weh.», «Jetzt alle … | ganz leise!»

## Уровень 42 «Puzzle» — готов

**Где:** стол в группе, пазл из 9 частей (собака на лугу).
**Что происходит:**
1. Пауль: «Ich mache alles alleine! Das ist mein Puzzle!» — шаг 1: «Paul, wir machen es zusammen. Abwechselnd!» — «Nein! Ich will alleine!» — **шаг 2**: «Nein, Paul! Das Puzzle ist für uns beide. Ein Teil du, ein Teil ich.» — «Okay. Abwechselnd. Du fängst an!»
2. Кладём **по очереди**: Эмили — нажимаем на часть, она встаёт на место; «Jetzt du, Paul!» — Пауль кладёт сам. Части считаем.
3. Последней части нет! Изабель: «Vielleicht ist es unter dem Tisch?» — ищем: стул, коробка, стол. «Ich habe es gefunden! Es war unter dem Tisch.»
4. Пауль: «Ich will das letzte Teil legen!» — Эмили: «Wir legen das letzte Teil zusammen!» Пазл готов, считаем все 9 частей.

**Лестница:** шаг 2. **Счёт:** до 9. **Повторяем предлоги:** unter dem Tisch.
**Кусочки:** «Nein, Paul! | Das Puzzle ist für uns beide. | Ein Teil du, … | ein Teil ich.», «Ich habe es gefunden! | Es war unter dem Tisch.»

## Итог сессии 2.11

**Сделано 19 новых уровней (24–42)**, все проходятся от начала до конца (проверено автопроходом в браузере, ошибок нет), все есть на карте после уровня 23 и открываются по очереди, как старые. Новые знакомые попадают в альбом друзей, за уровни дают косточки.

**Чему учат вместе:**
- **Лестница настойчивости** в разных конфликтах: вежливо → твёрдо и громче (обидчик отступает, если голос громкий) → «Stopp!» с ладонью → позвать Хайке. Не везде до конца: в 26 и 34 — до взрослого, в 28, 33, 38 — до «Stopp», в остальных хватает второго шага, в 30 и 36 — первого.
- **Когда неправа сама Эмили**: 25 (качнулась — «Stimmt. Entschuldigung.»), 26 (взяла чужой мелок), 27 (наступила на ногу), 30 (выхватила стетоскоп), 33 (наступила на линию), 35 (сломала кучу листьев).
- **Помириться**: «Schon gut. Wieder Freunde?», «Entschuldigung», «Wollen wir zusammen…», принять в игру другого (34, 40), уступить роль (39).
- **Новое для игры**: шёпот (31 — громко не засчитывается), говорить перед группой (37), можно сказать «нет» (37), проигрывать по-доброму (36), договориться и держать слово (40), «слишком громко» (41).
- **Игры**: Laternenlauf, Ochs am Berg, мелки, Stopptanz, Memory, скакалка, доктор, Stille Post, Ich sehe was, классики, Schnick Schnack Schnuck, Mama-Papa-Kind, Feuer-Wasser-Sturm, кукольный театр, кубик, музыка, пазл. Народные стишки: «Laterne, Laterne», «Ene, mene, muh», «Teddybär, Teddybär». Музыка — своя, кодом.

**Озвучка:** все реплики — Chatterbox, теми же голосами (Эмили, Абиха, Изабель, Пауль, Хайке, ведущая, русские подсказки, Марк — голос Эмили выше). Озвучка идёт на GitHub; пока у фразы нет записи, её говорит голос телефона, уровень всё равно работает. Слишком длинные записи (с «бормотанием» в конце) переделываются автоматически.

**Задание для ChatGPT:** `for_chatgpt/CONFLICT_POSES.md` — позы Пауля и Изабель (сердится, плачет, отдаёт, извиняется, спиной, «замер»), Эмили (жест «Stopp», руки на поясе, «прости», с фонариком), Хайке в куртке. Пока стоят заглушки (обычная поза + слёзы кодом).

**Что предлагаю дальше:**
1. Проверить новые уровни на телефоне и iPad — особенно громкость на «твёрдых» шагах (если засчитывает слишком легко или слишком трудно — поменять одну цифру в `js/firm.js`) и шёпот в «Stille Post».
2. Послушать несколько новых записей: если какая-то звучит плохо — назвать её, переделаю только её.
3. Заказать позы в ChatGPT по заданию — уровни станут живее.
4. Следующие уровни — из запаса идей в `LEVELS_PLAN.md`.

**Опубликовано 2.11:** https://igorbal-dev.github.io/Emily-game/ — уровни 24–42 на карте (прошлая версия сайта — v12, размер сайта 623 МБ из ~1000).
**Не доозвучено в момент публикации:** 51 фраза уровней 40–42 (GitHub ещё генерировал). Пока их говорит голос телефона. В следующей сессии: `git pull` ветки `claude/chatterbox-proby-dmel1d`, `python3 tools/cb_import.py …/samples/chatterbox`, `python3 tools/build_minigames.py`, `sh tools/publish.sh "…"`.
Пять записей были слишком длинными (лишнее «бормотание» после короткого слова, например «Feuer.») — теперь импорт сам обрезает такой хвост с затуханием.


# Ночная сессия 18–19.12: новые уровни 43–54

## Уровень 43 «Garderobe» — готов

**Где:** раздевалка садика зимой (вешалка с крючками и табличками-значками, скамейка с тапочками, дверь на улицу — за ней снег). Герои: Эмили, Абиха, Пауль, Хайке.
**Что происходит:**
1. Хайке: «Wir gehen raus! Es ist kalt. Zieht euch warm an!» Одеваем Эмили: ведущая называет вещь — находим её среди вещей в уголке Эмили (не та — вещь качается, название звучит ещё раз). Куртка — «Meine Jacke.», сапоги — их два, считаем 1–2 — «Meine Stiefel.», шарф — «Mein Schal.» (тренируем mein / meine). Каждая вещь надевается на Эмили.
2. «Und die Mütze?» Шапки на крючке нет. Входит Пауль — в розовой шапке Эмили (его синяя лежит на скамейке). Находим розовую шапку. Это **не вредность, а ошибка**, поэтому шаг 1 спокойный: «Paul, das ist meine Mütze. Deine ist blau.» — Пауль не верит: «Nein, das ist meine!»
3. Как доказать без ссоры? «Jedes Kind hat ein Zeichen. Emily hat das Herz.» — находим табличку-сердечко среди значков (сердечко, солнце, звезда); на экране крупно появляется шапка — на ней то же сердечко. **Шаг 2**, твёрдо: «Doch, Paul! Schau, da ist mein Zeichen!» — «Oh, stimmt! Entschuldigung, Emily.» Эмили принимает извинение и сама отдаёт ему синюю шапку: «Kein Problem! Hier ist deine Mütze.»
4. Абиха: «Meine Jacke geht nicht zu. Kannst du mir helfen?» — «Ja, ich helfe dir.» — три нажатия, молния едет вверх. «Danke, Emily!»
5. Варежки: первую Эмили надевает сама, вторая не надевается (в варежке неудобно). Не плакать и не злиться, а попросить: «Abiha, hilfst du mir bitte?» — «Na klar! Gib mir deine Hand.» — надеваем вторую, считаем 1–2. «Danke, Abiha!»
6. Считаем, сколько вещей надела Эмили (5). Хайке открывает дверь, за ней снег: «Fertig! Wir gehen raus!»

**Лестница:** шаг 2 (без обидчика — Пауль просто ошибся). **Счёт:** пары 1–2 (сапоги, варежки), вещи до 5. **Новое:** отличать ошибку от вредности, доказать спокойно (значок), принять извинение («Kein Problem!»), помочь и самой попросить помощи; mein / meine / deine, цвета rosa / blau.
**Кусочки:** «Paul, das ist … | meine Mütze. | Deine ist blau.», «Doch, Paul! | Schau, da ist … | mein Zeichen!», «Kein Problem! | Hier ist … | deine Mütze.», «Abiha, … | hilfst du mir … | bitte?», «Fertig! | Wir gehen raus!»
**Заглушки:** зимней одежды у героев нет, поэтому она нарисована кодом поверх картинок: у Эмили (картинка в голубой куртке) — сапоги, шарф, шапка с сердечком и варежки; у Пауля — куртка, штаны, сапоги, шапка; у Хайке — шарф; у Абихи — расстёгнутая молния. Из-за этого Эмили и Пауль в этом уровне не меняют позу (не машут и не прыгают, только подпрыгивают на месте). Шапка Абихи на её картинке тоже розовая (светлее, без значка). **19.12:** Хайке — в настоящем зимнем пальто (наряд win); Абиха — новые картинки в пуховике (молния подогнана).

## Уровень 44 «Adventskalender» — готов

**Где:** группа садика в декабре. На стене большой адвент-календарь — 24 мешочка с числами на трёх шнурах (1–17 уже открыты и пустые). Потом — стол с адвентским венком и четырьмя свечами, гирлянда, за окнами снег. Герои: Эмили, Пауль, Изабель, Абиха, Хайке.
**Что происходит:**
1. Разминка с числами: «Wo ist die Fünf?», «Und wo ist die Zehn?» — находим мешочек с нужным числом (ошиблась два раза — остаётся светиться только нужный ряд, четыре раза — только соседние мешочки; Эмили называет найденное число).
2. Хайке: «Jeden Tag macht ein Kind ein Säckchen auf. Heute ist der Achtzehnte. Wer ist dran?» — «Ich bin dran!» — находим 18, мешочек начинает светиться.
3. Подбегает Пауль: «Ich will aufmachen!» — шаг 1: «Paul, heute bin ich dran.» — «Ich will aber!» — **шаг 2**, твёрдо: «Nein, Paul! Du warst gestern dran. Heute bin ich dran.» — «Na gut.»
4. Открываем 18-й мешочек: из него вылетают два печенья-звёздочки (считаем 1–2) — «Oh! Zwei Plätzchen!» Эмили отстояла свою очередь — и сама, по доброй воле, делится: «Eins für mich, eins für dich.» Пауль: «Juhu! Danke, Emily!»
5. Изабель грустит: «Und ich? Wann bin ich dran?» Карточки: посмеяться над ней (мягко неверно: «Auslachen tut weh. Das macht Emily nicht.») или утешить. «Morgen ist der Neunzehnte. Zeig Isabel die Neunzehn!» — находим 19 — «Morgen bist du dran, Isabel!» — «Juhu! Danke!»
6. «Wie viele Säckchen sind noch zu?» — нажимаем на закрытые мешочки и считаем до 6: «Noch sechs Tage bis Weihnachten!»
7. Хайке: «Kommt zum Adventskranz! Wir zünden die Kerzen an.» — зажигаем четыре свечи по одной (1–4). Эмили: «Advent, Advent, ein Lichtlein brennt!» — и Хайке говорит весь народный стишок: «Advent, Advent, ein Lichtlein brennt. Erst eins, dann zwei, dann drei, dann vier, dann steht das Christkind vor der Tür.»

**Лестница:** шаг 2. **Счёт:** числа на слух до 24 (5, 10, 18, 19), счёт 1–2, до 6, 1–4. **Новое:** «сегодня моя очередь, твоя была вчера» (heute / gestern / morgen), отстоять своё — и после этого поделиться самой; утешить того, кому грустно ждать.
**Кусочки:** «Paul, heute … | bin ich dran.», «Nein, Paul! | Du warst gestern dran. | Heute bin ich dran.», «Eins für mich, … | eins für dich.», «Morgen bist du dran, … | Isabel!», «Advent, Advent, … | ein Lichtlein brennt!»
**Заглушки:** грустная Изабель — обычная поза + слёзы кодом; календарь, печенье, венок и свечи нарисованы кодом. По настоящему календарю 18 декабря горят только три свечи адвента — в игре зажигаем все четыре, как в стишке. **19.12:** грустная Изабель — настоящая поза «плачет» (Gemini).

## Уровень 45 «Plätzchen backen» — готов

**Где:** кухня садика перед Рождеством: большой стол, противень с тестом, духовка, на полке банки, за окном снег. Герои: Эмили, Абиха, Пауль, Хайке.
**Что происходит:**
1. Хайке: «Heute backen wir Plätzchen! Wir stechen sie mit Formen aus.» Ведущая называет формочку («Das Herz!», «Der Stern!», «Der Tannenbaum!») — нажимаем нужную (есть ещё месяц), формочка вырезает печенье на противне; считаем печенье.
2. Пауль сгрёб к себе все формочки. **Шаг 1**, вежливо: «Paul, darf ich bitte den Stern haben?» — «Nein! Ich brauche alle!» — **шаг 2**, твёрдо: «Das ist nicht fair! Wir teilen.» — «Okay. Hier, der Stern.» — «Danke!» Звезда: «Ich nehme den Stern.» Дорезаем печенье любыми формочками — на противне 7, считаем до 7.
3. Противень едет в духовку и выходит горячим, от него идёт пар. Хайке: «Vorsicht, heiß! Noch nicht anfassen!» — карточки (схватить сразу / подождать) → «Wir müssen warten.» Нажимаем на кухонный таймер — считаем до 10, пар уходит.
4. Посыпка по цветам: красная, потом зелёная (нажать баночку нужного цвета). Эмили несёт Абихе жёлтую посыпку — баночка падает, всё рассыпалось. Теперь неправа Эмили: «Entschuldigung, Abiha! Das war keine Absicht.» — «Nicht schlimm! Hilfst du mir?» — собираем три кучки, посыпаем вместе.
5. Делим поровну: по два печенья Паулю, Абихе и Эмили (на тарелки, считаем 1–2) — «Jeder bekommt zwei. Das ist fair!» Одно осталось — нажимаем на Хайке: «Das ist für dich, Heike!» — «Oh, danke schön! Mmm, lecker!»

**Лестница:** шаги 1–2 (Пауль жадничает). **Счёт:** печенье до 7, таймер до 10, по два каждому. **Новое:** формы Herz / Stern / Tannenbaum / Mond, горячее — подождать, нечаянно — извиниться, делить поровну, угостить взрослого.
**Кусочки:** «Paul, … | darf ich bitte … | den Stern haben?», «Das ist nicht fair! | Wir teilen.», «Ich nehme … | den Stern.», «Entschuldigung, Abiha! | Das war keine Absicht.», «Jeder bekommt zwei. | Das ist fair!»
**Позы:** Пауль тянет формочки к себе, сердится («Nein!»), протягивает звезду; Эмили на шаге 2 — руки в боки, извиняется — настоящие картинки. **Заглушки:** огорчённая Абиха (стоит обычно), Хайке «Vorsicht, heiß!» без жеста, на карточке «схватить» Эмили просто машет.

## Уровень 46 «Schneemann» — готов

**Где:** двор садика зимой, идёт снег (дом садика с тёплыми окнами, ёлки в снегу). Герои в зимней одежде: Эмили, Абиха, Изабель, Пауль, Хайке в пальто.
**Что происходит:**
1. Эмили сама предлагает: «Wollen wir einen Schneemann bauen?» — Абиха: «Au ja! Wir brauchen drei Kugeln.» Катаем три снежных шара: каждое нажатие — шар катится и растёт (маленький катит Абиха). Считаем шары 1–3.
2. Ставим по размеру: «Welche Kugel kommt nach unten?» — находим самый большой (не тот — шар качается, вопрос ещё раз) — «Die große Kugel kommt nach unten.»; «Und welche Kugel kommt in die Mitte?» — средний; маленький сверху. У снеговика появляется лицо.
3. Пуговицы: пять камушков на снегу — нажимаем, они летят на снеговика, считаем 1–5.
4. **Конфликт 1.** Изабель кидает снежок Эмили в лицо («Platsch!»). Шаг 1: «Isabel, nicht ins Gesicht!» — Изабель хихикает и замахивается снова — **шаг 3** с ладонью вперёд, громко: «Stopp! Hör auf! Das tut weh.» (громче — Изабель отступает). «Entschuldigung. Ich wollte nur Spaß machen.» Эмили предлагает правило: «Schneebälle nur auf die Beine, okay?» — «Okay! Nur auf die Beine.»
5. **Конфликт 2.** Пауля не позвали играть: «Ihr habt mich nicht gefragt! Dann mache ich euren Schneemann kaputt!» Эмили встаёт между ним и снеговиком, **шаг 2**: «Nein, Paul! Wir haben ihn zusammen gebaut.» Пауль грустит (слёзы). Ведущая: «Paul ist traurig. Er möchte auch mitspielen.» — Эмили зовёт его в игру: «Willst du die Nase machen?» — «Au ja! Wo ist die Möhre?» Ищем морковку в трёх сугробах (палка, варежка, морковка) — Пауль сам ставит снеговику нос.
6. **Неправа Эмили.** Абиха приносит шляпу: «Und ich habe einen Hut für ihn!» Эмили от радости подпрыгивает, нечаянно толкает снеговика — шляпа падает. «Entschuldigung! Ich helfe dir.» — «Nicht schlimm! Setz ihm den Hut wieder auf!» — нажимаем на шляпу, она снова на снеговике.
7. Пуговицы по очереди светятся — Эмили считает 1–5. «Unser Schneemann ist fertig!» Хайке: «Oh! Was für ein schöner Schneemann!» Все прыгают и смеются.

**Лестница:** шаг 1 → шаг 3 (Изабель), шаг 2 (Пауль). **Счёт:** 1–3 (шары), 1–5 (пуговицы, два раза). **Новое:** groß / mittel / klein, unten / in der Mitte / oben; остановить словами и договориться о правиле; понять, почему другой злится, и позвать его в игру; нечаянно — извиниться и помочь.
**Кусочки:** «Wollen wir … | einen Schneemann … | bauen?», «Die große Kugel … | kommt nach unten.», «Isabel, … | nicht ins Gesicht!», «Stopp! Hör auf! | Das tut weh.», «Schneebälle … | nur auf die Beine, … | okay?», «Nein, Paul! | Wir haben ihn … | zusammen gebaut.», «Willst du … | die Nase machen?», «Entschuldigung! | Ich helfe dir.», «Unser Schneemann … | ist fertig!»
**Заглушки:** зимняя одежда — настоящие картинки (наряд win, Абиха — out). Эмоций в зимнем пока нет: Эмили «больно» — surprised, Эмили «извиняется» — стоит; Изабель «замахивается» — машет, «хохочет» — говорит, «извиняется» — стоит; Пауль «злится» — говорит, «плачет» — стоит + слёзы кодом. Все заглушки — в таблице POSE в начале кода уровня.

## Уровень 47 «Schlittenfahren» — готов

**Где:** снежная горка в парке (вдали дома Берлина и ёлки, идёт снег), одни санки на двоих с Абихой, рядом бегает Тео. Герои в зимней одежде: Эмили, Абиха, Пауль, Изабель.
**Что происходит:**
1. «Komm, wir ziehen zusammen!» — тащим санки в гору: каждое нажатие на санки — шаг, считаем шаги 1–6.
2. Наверху Абиха: «Wir sind oben! Wer fährt zuerst?» — Эмили уступает: «Du zuerst, dann ich.» — «Danke, Emily!» (Абиха садится в санки).
3. Внизу на дорожке стоит Пауль. Ведущая: «Halt! Unten steht Paul. Ruf ganz laut: Bahn frei!» — **громко, но по-доброму** (T.firm: чем громче, тем дальше Пауль отходит): «Bahn frei!» — «Oh! Ich gehe zur Seite!» Нажимаем на санки — Абиха едет вниз (спуск 1). «Haha! Das macht so viel Spaß!»
4. Абиха привозит санки наверх: «Jetzt bist du dran, Emily!» — Эмили сама кричит «Bahn frei!» и едет (спуск 2). «Das macht Spaß! Danke, Abiha!»
5. **Конфликт.** Изабель садится на их санки: «Ein Schlitten! Jetzt fahre ich!» Шаг 1: «Isabel, das ist unser Schlitten.» — «Ich will aber auch fahren!» — **шаг 2**, твёрдо: «Dann frag bitte! Nicht einfach nehmen.» Изабель слезает и спрашивает: «Okay. Darf ich auch mal fahren?» — «Ja! Komm, wir fahren zusammen!»
6. **Неправа Эмили.** Эмили и Изабель тащат санки наверх и едут вдвоём (спуск 3) — и забыли крикнуть «Bahn frei!»: «Oh nein! Emily hat vergessen zu rufen. Und da steht Paul!» Санки задевают Пауля: «Hey! Pass doch auf!» — «Entschuldigung, Paul! Hast du dir wehgetan?» — «Nein, alles gut.» — «Nächstes Mal rufe ich: Bahn frei!»
7. Замёрзли. Абиха: «Brr! Mir ist kalt.» — Эмили: «Möchtest du Tee?» — «Ja, bitte!» Нажимаем на термос — каждый ребёнок получает чашку, считаем 1–4.

**Лестница:** громкость «Bahn frei!» (шаг 2 по-доброму), шаг 1 → шаг 2 (Изабель). **Счёт:** шаги 1–6, спуски 1–3, чашки 1–4. **Новое:** уступить («Du zuerst, dann ich.»), громко предупредить, спросить разрешения вместо «просто взять», признать свою ошибку и пообещать в следующий раз; предложить другому (Tee).
**Кусочки:** «Komm, … | wir ziehen zusammen!», «Du zuerst, … | dann ich.», «Isabel, … | das ist … | unser Schlitten.», «Dann frag bitte! | Nicht einfach nehmen.», «Ja! Komm, … | wir fahren … | zusammen!», «Entschuldigung, Paul! | Hast du dir … | wehgetan?», «Nächstes Mal … | rufe ich: … | Bahn frei!»
**Заглушки:** зимняя одежда — настоящие картинки (наряд win, Абиха — out); Эмили и Абиха сидят в санках настоящей позой «сидит». Изабель в санках пока стоит, обрезана по пояс (нет isabel_sit_win). Эмоций в зимнем нет: Изабель «упрямится» — говорит, «просит» — стоит; Пауль «сердится» — говорит; Эмили «извиняется» — стоит; Абиха «мёрзнет» — стоит и дрожит (кодом). Все заглушки — в таблице POSE в начале кода уровня.

## Уровень 48 «Weihnachtsbaum» — готов

**Где:** группа в садике перед Рождеством: большая ёлка на красном коврике, на столике у Хайке — коробка с шарами, за окном снег, на полу кнопка гирлянды. Герои: Эмили, Изабель, Пауль, Хайке.
**Что происходит:**
1. Хайке: «Heute schmücken wir den Weihnachtsbaum! Hier sind die Kugeln.» Ведущая называет цвет — нажимаем шар в коробке («Eine rote Kugel!»; не тот цвет — «Das ist eine andere Farbe. Schau genau!»), потом место — на ёлке светятся три части: верх, середина, низ. Красный — «Die Kugel kommt nach oben.» (Эмили повторяет), синий — nach unten, жёлтый — in die Mitte.
2. Изабель вешает два шара, Пауль несёт серебряный — спотыкается, шар падает и разбивается. Пауль плачет: «Oh nein! Die Kugel ist kaputt! Das wollte ich nicht!» Изабель сердится: «Paul macht immer alles kaputt!» Карточки (тоже ругать / утешить) → Эмили — Изабель: «Isabel, das war keine Absicht.», Паулю: «Nicht schlimm, Paul. Das kann passieren.» **Нечаянно — не нарочно.**
3. Осколки руками не трогаем: «Vorsicht, Scherben! Nicht anfassen!» — нажимаем на Хайке, Эмили зовёт взрослого: «Heike, eine Kugel ist kaputt!» — «Danke, Emily! Ich fege die Scherben weg.» Хайке подметает, Пауль получает новый зелёный шар и вешает его сам.
4. Считаем шары на ёлке (нажимаем по одному): 6.
5. Звезда на верхушку. Эмили: «Heike, kannst du mich bitte hochheben?» Изабель: «Ich will auch den Stern aufhängen!» Договариваемся: «Ich hänge den Stern auf, und du machst das Licht an. Okay?» — «Okay! Abgemacht!» Хайке поднимает Эмили — нажимаем на звезду, она садится на верхушку.
6. Изабель нажимает кнопку гирлянды — огоньки загораются по одному, считаем до 8. Хайке поёт: «O Tannenbaum, o Tannenbaum, wie grün sind deine Blätter!» — «Frohe Weihnachten!»

**Лестница:** не нужна — конфликт без обидчика (Пауль не виноват). **Счёт:** шары до 6, огоньки до 8. **Новое:** цвета с артиклем (eine rote / blaue / gelbe Kugel), oben / unten / in der Mitte, нечаянно — не нарочно, утешить, осколки не трогать и позвать взрослого, договориться (каждому своё дело).
**Кусочки:** «Die Kugel … | kommt nach oben.», «Isabel, … | das war keine Absicht.», «Nicht schlimm, Paul. | Das kann passieren.», «Heike, … | eine Kugel … | ist kaputt!», «Heike, … | kannst du mich … | bitte hochheben?», «Ich hänge den Stern auf, … | und du machst das Licht an. | Okay?»
**Позы:** Пауль спотыкается (freeze), плачет (cry), радуется (laugh); Изабель пугается (scared), сердится (angry), понимает (sorry), обижается «Ich will auch…» (offended), радуется (laugh); на карточке «ругать» Эмили руки в боки (hips) — настоящие картинки. **Заглушки:** Пауль несёт шар (стоит обычно), Изабель нажимает кнопку (прыгает), Хайке подметает (стоит, веник и совок нарисованы рядом) и поднимает Эмили (Эмили сама плавно поднимается рядом с ней), Эмили тянется к звезде (машет), утешает Пауля (стоит).

## Уровень 49 «Fangen» — готов

**Где:** двор садика (большое дерево с красной лентой — «домик», скамейка с бутылкой воды). Герои: Эмили, Абиха, Изабель, Пауль.
**Что происходит:**
1. Кто водит? Эмили считает народную считалку «Ich und du, Müllers Kuh, Müllers Esel, das bist du!» — нажимаем по очереди на детей (над каждым появляется палец-указатель). Водит Пауль: «Wir spielen Fangen! Ich bin dran!», считает «Eins, zwei, drei!» — все разбегаются.
2. Пауль гонится за Эмили: нажимаем на дерево — каждый раз Эмили делает шаг, Пауль догоняет. Добежала — «Frei!». У дерева можно стоять недолго: нажимаем на дерево и считаем до пяти.
3. Эмили выбегает — Пауль пятнает и толкает («Hab dich! Du bist dran!»). Шаг 1: «Aua! Nicht so doll, Paul!» — он толкает ещё раз («Du bist! Du bist!») — шаг 2, твёрдо: «Paul, nicht schubsen! Nur antippen.» — «Okay. Entschuldigung, Emily.»
4. Теперь водит Эмили: Пауль бегает туда-сюда, его надо поймать пальцем. Эмили пятнает легко: «Du bist!».
5. Своя граница: Эмили запыхалась (облачка пара) — «Stopp, ich brauche eine Pause!». Пауль: «Keine Pause! Ich krieg dich!» — шаг 2: «Nein, Paul! Pause ist Pause!» — «Okay. Entschuldigung, Emily.» Эмили идёт к скамейке: нажимаем на бутылку — три глотка (считаем 1–3, вода убывает), потом «tief einatmen … und ausatmen» (Эмили дышит).
6. Честность: Пауль запятнал Изабель, она спорит: «Gar nicht! Du hast mich nicht berührt!» Эмили всё видела со скамейки и говорит правду, хотя Изабель — подруга: «Doch, Isabel. Ich habe es gesehen.» — «Na gut. Dann bin ich eben dran.»
7. «Ich spiele wieder mit!» Абиха бежит, спотыкается и падает — все сразу останавливаются. «Hast du dir wehgetan?» — «Ein bisschen. Hilfst du mir hoch?» — нажимаем на Абиху, Эмили помогает встать. Все запыхались и смеются.

**Лестница:** шаги 1–2 два раза (толкается; не даёт отдохнуть). **Счёт:** до 5 у дерева, 3 глотка воды. **Новое:** сказать о своей усталости («Ich brauche eine Pause»), правило «только дотронуться, не толкать», честное слово против «своих».
**Кусочки:** «Aua! | Nicht so doll, Paul!»; «Paul, nicht schubsen! | Nur antippen.»; «Stopp, … | ich brauche … | eine Pause!»; «Nein, Paul! | Pause ist Pause!»; «Doch, Isabel. | Ich habe es gesehen.»
**Заглушки:** у Пауля и Изабель нет поз «бежит/толкает» — они двигаются стоя; Абиха без куртки (в куртке у неё нет поз «бежит» и «сидит»). Не озвучено 30 новых фраз (пока голос браузера); уже записанные взяты из мини-игры «догонялки»: «Wir spielen Fangen! Ich bin dran!», «Eins, zwei, drei!», «Ich krieg dich!», «Hab dich! Du bist dran!», «Danke, Emily!».

## Уровень 50 «Hindernislauf» — готов

**Где:** спортзал садика (шведская стенка, маты; скамейка, цветной туннель, верёвка на стойках, обручи). Герои: Эмили, Абиха, Изабель, Пауль, Хайке.
**Что происходит:**
1. Хайке показывает полосу (препятствия по очереди светятся): «Zuerst über die Bank! Dann durch den Tunnel! Dann unter dem Seil durch! Und zum Schluss in den Reifen springen!» Потом Хайке называет шаг — надо нажать нужное препятствие (ошибся — Хайке повторяет). Эмили идёт по скамейке, пролезает через туннель, пригибается под верёвкой, прыгает в обруч.
2. Пять цветных обручей в ряд: «Wie viele? Tipp auf die Reifen und zähl mit!» — Эмили прыгает из обруча в обруч, считаем 1–5.
3. Очередь: «Bitte hinten anstellen!» Пауль лезет вперёд: «Ich will Erster sein!» — «Paul, hinten anstellen, bitte.» — «Na gut.»
4. Абиха боится скамейки: «Die Bank ist so hoch. Ich habe Angst.» Карточки: посмеяться над Абихой (мягко неверно: «Auslachen tut weh. Abiha braucht Mut.») / подбодрить. Эмили: «Du schaffst das, Abiha!», «Ich halte deine Hand.» Нажимаем на Абиху — шаг за шагом (1, 2), на третьем шаге она срывается и падает.
5. Пауль смеётся: «Haha! Abiha ist runtergefallen!» — **заступаемся за подругу**: шаг 1 «Paul, lach nicht!» — он смеётся дальше — шаг 2, твёрдо: «Hör auf zu lachen! Das ist nicht nett.» — Пауль замолкает. Эмили Абихе: «Alles okay? Versuch es noch mal!» — снова шаги (1–4), получилось, все радуются: «Bravo, Abiha!»
6. Очередь Пауля: скамейку он проходит, а в туннеле застревает (в темноте видны глаза): «Hilfe! Hier ist es so dunkel! Ich habe Angst!» Эмили не смеётся в ответ, а помогает: «Du schaffst das auch, Paul!» — нажимаем на туннель три раза, Пауль вылезает: «Danke, Emily. Entschuldigung, Abiha.» — «Okay! Hihi!»
7. Хайке: «Ihr seid ein tolles Team! Jeder bekommt eine Medaille.» — нажимаем на детей, каждому медаль, считаем 1–4.

**Лестница:** шаг 1 (очередь); шаги 1–2 — впервые **за другого** (над подругой смеются). **Счёт:** 5 обручей, шаги по скамейке (до 4), 4 медали. **Новое:** предлоги über / durch / unter, порядок zuerst / dann / zum Schluss; подбодрить («Du schaffst das!»), не смеяться в ответ.
**Кусочки:** «Paul, … | hinten anstellen, bitte.»; «Du schaffst das, … | Abiha!»; «Ich halte … | deine Hand.»; «Hör auf zu lachen! | Das ist nicht nett.»; «Alles okay? | Versuch es noch mal!»; «Du schaffst das … | auch, Paul!»
**Заглушки:** у Эмили нет позы «ползёт/пригнулась» без куртки — под верёвкой она просто становится маленькой, в туннеле её не видно; у Пауля нет позы «смеётся» (прыгает + запись смеха). Не озвучено 31 новая фраза (пока голос браузера). **19.12:** Пауль смеётся настоящей позой «хохочет» (Gemini).

## Уровень 51 «Regentag» — готов

**Где:** сначала гардероб садика (полки с вещами, за окном дождь), потом парк под дождём: мокрая дорожка с шестью лужами, лужайка с кустиком травы. Хайке, Эмили, Абиха, Изабель, Пауль — все в уличной одежде (Абиха в пуховике, Изабель и Пауль в зимних куртках и шапках, Хайке в пальто).
**Что происходит:**
1. **Одеваемся для дождя.** Хайке: «Es regnet! Wir gehen trotzdem raus. Zieht eure Gummistiefel und Regenjacken an!» На полках шесть вещей: резиновые сапоги, дождевик, зонт — и «солнечные» очки, шляпа, сандалии (нажали не то — «Das ist für die Sonne. Was brauchst du im Regen?»). Выбрали сапоги — «Ich brauche Gummistiefel.», зонт — «Ich brauche einen Regenschirm.»
2. **Лужи.** В парке у Эмили жёлтые сапоги и красный зонт в горошек. Нажимаем на лужи — Эмили прыгает, брызги, считаем 1–6; после первой — «Platsch!»
3. **Зонт на двоих.** Прибегает Абиха без зонта, с шапки капает: «Brr! Ich habe keinen Schirm. Ich werde ganz nass!» — Эмили: «Komm unter meinen Schirm!» Зонт становится шире, Абиха под ним: «Danke, Emily!»
4. **Конфликт.** Изабель прыгает в лужу рядом и обрызгивает Эмили: «Hihi!» Шаг 1: «Isabel, hör bitte auf. Ich werde nass!» — «Das ist doch lustig!» и снова брызги. **Шаг 2** (громко): «Nein! Ich will das nicht. Spritz in die Pfütze, nicht auf mich!» — Изабель отступает: «Okay. Entschuldigung, Emily.» — и прыгает в дальнюю лужу, где никого нет (брызгаться можно, но не на других).
5. **Дождевой червяк.** На дорожке червяк. Пауль: «Iiih, ein Wurm! Ich trete drauf!» — Эмили: «Nein, Paul! Der Regenwurm lebt. Tu ihm nicht weh!», «Wir bringen ihn ins Gras.» Нажимаем на листик (Эмили приседает и поддевает червяка), потом на траву — червяк уползает в траву. Пауль: «Okay … Tschüss, Wurm!»
6. **Радуга.** «Der Regen hört auf. Die Sonne kommt raus!» Зонты закрываются, четыре цветные капли — нажимаем по названию цвета (rot, gelb, grün, blau), с каждой появляется полоса радуги. «Schau mal, ein Regenbogen!» Все радуются.

**Лестница:** шаг 2. **Счёт:** 1–6 (лужи). **Новое:** вещи для дождя (Gummistiefel, Regenschirm), поделиться зонтом, сказать «нет» брызгам, бережно с живым (червяк), цвета радуги.
**Кусочки:** «Ich brauche … | Gummistiefel.», «Ich brauche … | einen Regenschirm.», «Komm … | unter meinen Schirm!», «Isabel, … | hör bitte auf. | Ich werde nass!», «Nein! | Ich will das nicht. | Spritz in die Pfütze, … | nicht auf mich!», «Nein, Paul! | Der Regenwurm lebt. | Tu ihm nicht weh!», «Wir bringen ihn … | ins Gras.», «Schau mal, … | ein Regenbogen!»
**Заглушки:** эмоций в уличной одежде нет — Изабель «смеётся и брызгается» прыжком (нужна isabel_laugh_win), извиняется обычной позой (isabel_sorry_win), Пауль «Iiih!» позой «говорит» (paul_angry_win); Эмили «обрызгали» — «удивлена» (emily_angry_out), «Nein, Paul!» — «машет» (emily_stopp_out); Абиха мёрзнет — стоит + капли кодом (abiha_cold_out). Жёлтые сапоги Эмили и зонты нарисованы кодом поверх картинок. Все позы — в одном месте в начале скрипта (POSE, пометки STUB).

## Уровень 52 «Wichteln» — готов

**Где:** группа в садике перед Рождеством: ёлка с гирляндой, под ней четыре подарка (два больших и два маленьких, красные и зелёные), за окном снег. Слева направо Изабель, Пауль, Абиха, Эмили, справа Хайке.
**Что происходит:**
1. **Раздаём подарки по описанию.** «Heute ist Wichteln in der Kita! Jedes Kind hat ein kleines Geschenk mitgebracht.» Хайке: «Das große rote Geschenk ist für Paul.» — нажимаем нужный (большой/маленький + цвет; ошиблась — подарок качается, Хайке повторяет), он летит к Паулю, считаем 1, Эмили: «Das ist für dich, Paul!» — «Juhu! Danke, Emily!» Так же «das kleine rote» — Изабель, «das kleine grüne» — Абиха (этот подарок принесла сама Эмили), «das große grüne» — сама Эмили. Считаем 1–4.
2. **Терпение.** Хайке: «Gleich machen wir alle zusammen auf. Ich mache noch schnell die Lichter an.» Пока она у ёлки, Пауль хватает подарок Эмили и трясёт: «Was ist denn da drin? Ich mach mal auf!» Шаг 1: «Paul, das ist mein Geschenk. Bitte nicht aufmachen.» — «Nur ganz kurz! Ich bin so neugierig!» **Шаг 2** (громко): «Nein! Leg es bitte zurück. Wir machen alle zusammen auf.» — Пауль отдаёт: «Okay! Hier, bitte!» Огоньки на ёлке загораются.
3. Изабель надулась: «Das ist unfair! Paul hat ein größeres!» — Эмили: «Klein ist auch schön. Schau mal rein!» — «Ach so. Okay!»
4. **Угадываем по форме.** «Was ist wohl in Pauls Geschenk? Es ist rund.» В облачке книга, мяч, мишка — нажимаем мяч: «Ich glaube, das ist ein Ball!»
5. **Открываем все вместе:** три нажатия на свой подарок — «eins, zwei, drei!» — бумага разлетается. У Пауля мяч (угадали!), у Абихи снежный шар, у Изабель наклейки, у Эмили… носки.
6. **Спасибо за любой подарок.** «Oh … Socken.» Карточки: «Bäh, Socken!» (мягко неверно: «Bäh sagen wir nicht, das macht traurig. Für ein Geschenk sagen wir Danke!») и «Danke schön!» — Эмили говорит «Danke schön!»
7. Абиха трясёт снежный шар: «Oh, eine Schneekugel! Das gefällt mir!» — Эмили: «Das freut mich!»
8. **Изабель делится.** У Изабель шесть наклеек — нажимаем и считаем 1–6. «Sechs Sticker! Ich teile mit euch!» — наклейки летят всем на кофточки (и Хайке тоже).
9. «Frohe Weihnachten!» — все прыгают.

**Лестница:** шаг 2. **Счёт:** 1–4 (подарки), 1–3 (открываем), 1–6 (наклейки). **Новое:** groß/klein + цвет, ждать, пока откроют все, благодарить за любой подарок, отвечать на похвалу «Das freut mich!», «маленькое тоже хорошее», делиться.
**Кусочки:** «Das ist für dich, … | Paul!», «Paul, das ist … | mein Geschenk. | Bitte nicht aufmachen.», «Nein! | Leg es bitte zurück. | Wir machen alle zusammen auf.», «Klein ist auch schön. | Schau mal rein!», «Ich glaube, … | das ist … | ein Ball!»
**Заглушки:** Эмили «даёт подарок» — машет (нужна emily_give_shoes), разочарована носками — «думает» (emily_sad_shoes), радуется — прыжок (emily_laugh_shoes), Хайке у ёлки — машет (спиной: sommer_back). Настоящие позы уже стоят: Эмили руки в боки (шаг 2, hips), Пауль тянет/отдаёт/смеётся/плачет (pull, give, laugh, cry), Изабель обиделась/даёт/смеётся (offended, give, laugh). Все позы — в одном месте (POSE, пометки STUB).

## Уровень 53 «Mittagessen» — готов

**Где:** столовая в садике: низкий стол, четыре места (Изабель, Абиха, Эмили, Пауль), справа Хайке с тележкой.
**Что происходит:**
1. **Накрываем на стол.** Хайке: «Jeder bekommt einen Teller und einen Löffel.» Нажимаем на стопку тарелок — каждому по тарелке, считаем 1–4; потом так же ложки, 1–4.
2. **Стишок перед едой** (как в настоящем садике): «Piep, piep, piep, wir haben uns alle lieb.» — «Guten Appetit!» Дети покачиваются хором.
3. Хайке накладывает: «Möchtest du Nudeln, Emily?» — «Ja, bitte.» — «Möchtest du auch Brokkoli?» Три карточки: «Igitt!» (мягко неверно: «Igitt sagen wir nicht am Tisch. Das geht auch höflich!»), «Nein, danke.» и «Nur ein bisschen, bitte.» — **обе вежливые верные**, Эмили выбирает сама (откажется — брокколи достанется Абихе; попробует — получит маленький кусочек).
4. Едим: три нажатия на тарелку, считаем ложки 1–3. Тарелка пустая: «Kann ich bitte noch mehr haben?» — «Na klar! Hier, bitte.»
5. **Конфликт.** На десерт пирог. Пауль свой уже съел и берёт кусок с тарелки Эмили. Шаг 1: «Paul, das ist mein Nachtisch.» — «Ich habe aber noch Hunger!» — **шаг 2**: «Nein! Nimm nichts von meinem Teller. Frag Heike!» Пауль идёт к Хайке: «Heike, kann ich bitte noch mehr haben?» — «Na klar, Paul! Schön, dass du fragst.» — и получает добавку (есть правильный способ получить то, что хочешь).
6. **Неправа Эмили:** опрокинула свой стакан, вода течёт по столу. «Oh! Entschuldigung. Ich hole einen Lappen.» — вытираем лужу (3 нажатия). Абиха: «Nicht schlimm! Das kann jedem passieren.»
7. «Ich bin satt.» — Хайке: «Stell bitte deinen Teller auf den Wagen.» — нажимаем на свою тарелку, она едет на тележку, остальные следом. «Das war lecker!»

**Лестница:** шаг 2. **Счёт:** 1–4 два раза (тарелки, ложки), 1–3 (ложки лапши). **Новое:** вежливо отказаться и вежливо попросить добавки; пролила — извинилась и сама вытерла.
**Кусочки:** «Piep, piep, piep, … | wir haben uns … | alle lieb.», «Nur ein bisschen, … | bitte.», «Kann ich bitte … | noch mehr haben?», «Paul, das ist … | mein Nachtisch.», «Nein! | Nimm nichts … | von meinem Teller. | Frag Heike!», «Oh! Entschuldigung. | Ich hole … | einen Lappen.»
**Заглушки:** дети стоят за столом (сидящих поз нет) — стол нарисован поверх, выглядит как «за столом». Картинка Эмили «смеётся» (emily_laugh) — в куртке, поэтому радость показана позой «прыжок». «Guten Appetit!» — готовая запись из уровня 34.

## Уровень 54 «Streit» — готов

**Где:** уголок для рисования в группе: мольберт с большой картиной, Эмили и Абиха. Изабель — в одном эпизоде, Хайке — в конце.
**Что происходит:**
1. **Рисуем вместе.** Выбираем жёлтый карандаш из четырёх («Tipp auf den gelben Stift!»), тремя нажатиями рисуем солнце. Абиха рисует цветы — нажимаем на каждый и считаем 1–5.
2. **Ссора.** Появляется блестящий карандаш — он один. Эмили: «Den will ich haben!» — Абиха: «Nein, ich! Ich habe ihn zuerst gesehen!» Тянут — карандаш ломается, на картине толстая каракуля. Абиха в сердцах: «Du bist nicht mehr meine Freundin!» — и уходит, скрестив руки. У Эмили слёзы. (Обе немного неправы.)
3. **Чувства — словами.** Три карточки: крикнуть «Du bist blöd!» и толкнуть — мягко неверно («Das macht den Streit nur schlimmer.»), верно — сказать, что чувствуешь: «Das macht mich traurig.», потом «Ich bin wütend.» Злиться можно: дышим три раза — нажимаем на шарик, он надувается и сдувается, считаем 1–3; тучка над головой Эмили тает, слёзы высыхают.
4. Изабель: «Komm, spiel mit mir! Abiha ist doof.» — Эмили не подхватывает: «Nein. Abiha ist meine Freundin. Wir haben nur Streit.» (ссора — не конец дружбы; о подруге плохо не говорим).
5. **Мириться.** Первый шаг делает Эмили: «Abiha, es tut mir leid. Ich wollte den Stift nicht kaputt machen.» — «Mir tut es auch leid. Du bist doch meine Freundin.» — «Wollen wir uns wieder vertragen?» — «Ja!» Нажимаем на подруг — они дают друг другу руку, сердечки; приговорка «Friede, Freude, Eierkuchen!»
6. **На будущее.** Две карточки: забрать карандаш себе (неверно) или по очереди → «Wir wechseln uns ab. Erst du, dann ich.» Карандаш склеивают скотчем, и из каракули по очереди рисуют радугу: полоска Абихи, полоска Эмили (нажатие) — 6 полосок.
7. Хайке выглядывает из-за мольберта (она всё видела, но не вмешивалась): «Ihr habt euch ganz alleine vertragen. Toll!» На картине — золотая звезда.

**Лестница:** нет — уровень про спокойный голос. **Счёт:** 1–5 (цветы), 1–3 (вдохи). **Новое:** назвать своё чувство, успокоиться дыханием, не говорить плохо о подруге, извиниться первой, меняться по очереди.
**Кусочки:** «Das macht mich … | traurig.», «Nein. Abiha ist … | meine Freundin. | Wir haben … | nur Streit.», «Abiha, … | es tut mir leid. | Ich wollte den Stift … | nicht kaputt machen.», «Wollen wir uns … | wieder vertragen?», «Friede, … | Freude, … | Eierkuchen!», «Wir wechseln uns ab. | Erst du, … | dann ich.»
**Заглушки:** грустной и сердитой Эмили нет — слёзы и тучка кодом; Абиха «отвернулась» — поза со скрещёнными руками. Картинки Эмили «смеётся» и «идёт» (emily_laugh, emily_walk) — в куртке, в группе не используются. «Ich bin wütend.» и «Ja!» Абихи — готовые записи (уровни 20 и 39). **19.12:** грустная Эмили — настоящая поза «плачет» (Gemini).

## Уровень 55 «Vögel füttern» — готов

**Где:** сад садика зимой: слева дом садика с тёплыми окнами, посередине кормушка-домик на столбе, справа большое голое дерево в снегу, за забором кусты. Герои в зимней одежде: Эмили, Абиха, Изабель, Пауль, Хайке в пальто.
**Что происходит:**
1. Воробей ищет корм в снегу: «Es ist Winter. Im Schnee finden die Vögel kein Futter.» — Эмили: «Der Vogel hat Hunger!» Хайке: «Wir helfen den Vögeln. Hier ist ein Vogelhaus!» Эмили: «Ich streue Körner ins Vogelhaus.» — нажимаем на пакет с кормом, 4 ложки сыплются в кормушку, считаем 1–4.
2. Абиха: «Und ich habe Meisenknödel! Die hängen wir an den Baum.» — три шарика в зелёной сетке, нажимаем — они летят на ветку и качаются, считаем 1–3.
3. Правило Хайке: «Gleich kommen die Vögel. Jetzt sind wir ganz leise und bewegen uns nicht.» (Хайке уходит в дом). Прилетает воробей — Изабель кричит «Juhu!», воробей вспархивает — Эмили шёпотом (T.soft, громко не засчитывается): «Psst! Ganz leise.»
4. **Птицы по описанию.** «Die Meise hat einen gelben Bauch. Wo ist die Meise?» — нажать на синицу, Эмили шёпотом: «Ich sehe eine Meise!»; «Der Spatz ist klein und braun.», «Die Amsel ist ganz schwarz.»; прилетает Rotkehlchen: «Das Rotkehlchen hat eine rote Brust.» — шёпотом «Ich sehe ein Rotkehlchen!» (не та птица — вспархивает, вопрос ещё раз).
5. **Неправа Эмили.** От радости бежит к кормушке — все птицы улетают. «Oh, das war zu schnell. Jetzt bin ich leise.» Абиха: «Nicht schlimm. Die Vögel kommen bestimmt wieder.» Птицы возвращаются — считаем птиц до 8 (три синицы, три воробья, дрозд, зарянка).
6. **Конфликт.** Пауль со снежком: «Hihi! Ich werfe einen Schneeball auf die Vögel!» Шаг 1: «Paul, bitte nicht! Die Vögel haben Angst.» — «Ach, nur ein kleiner Schneeball!» — **шаг 2** (громко, Пауль отступает): «Nein! Lass die Vögel in Ruhe!» — снежок падает, «Na gut.», Пауль плачет. «Paul ist traurig. Er möchte auch mitspielen.» — Эмили зовёт: «Willst du auch Futter streuen?» — «Au ja! Ganz leise.» Пауль сыплет корм из пакета на снег (3 горсти, считаем), птицы клюют.
7. Эмили шёпотом: «Guten Appetit, ihr Vögel!» Хайке возвращается: «Schaut mal, alle Vögel fressen! Ihr wart ganz leise. Toll!»

**Лестница:** шаг 1 → шаг 2 (Пауль). **Шёпот:** 4 фразы. **Счёт:** 1–4 (ложки), 1–3 (кнёдели), до 8 (птицы), 1–3 (горсти Пауля). **Новое:** названия птиц с артиклями (die Meise, der Spatz, die Amsel, das Rotkehlchen) и приметы (gelb, braun, schwarz, rot); тихо — когда нужно; признать «слишком быстро»; защитить животных словами и позвать обидчика помочь.
**Кусочки:** «Der Vogel … | hat Hunger!», «Ich streue … | Körner … | ins Vogelhaus.», «Ich sehe … | ein Rotkehlchen!», «Oh, das war … | zu schnell. | Jetzt bin ich … | leise.», «Paul, bitte nicht! | Die Vögel … | haben Angst.», «Nein! | Lass die Vögel in Ruhe!», «Willst du auch … | Futter streuen?», «Guten Appetit, … | ihr Vögel!»
**Заглушки:** нет — все позы настоящие (Gemini 19.12): emily_sorry_win, emily_hips_win, isabel_laugh_win, isabel_sorry_win, paul_laugh_win, paul_sorry_win, paul_cry_win. Птицы, кормушка, кнёдели, пакет с кормом — кодом (SVG).

## Уровень 56 «Eislaufen» — готов

**Где:** поход садика на каток в парке. Сначала у скамейки рядом с катком, потом на льду: белый бортик с синей полосой, фонари с гирляндой, ёлки, вдали дома Берлина. Герои в зимней одежде, на всех коньках — лезвия (код сам находит ступни на картинке позы и дорисовывает лезвие).
**Что происходит:**
1. «Heute geht die Kita Eislaufen! Zuerst ziehen alle die Schlittschuhe an.» Три пары коньков на снегу (синие, розовые, зелёные, каждый раз в другом порядке): «Emilys Schlittschuhe sind rosa. Tipp darauf!» Коньки на ногах, но не застёгнуты — Эмили шатается: «Heike, kannst du mir bitte die Schlittschuhe zumachen?» Хайке приседает, щёлк-щёлк: «Na klar! So, jetzt sind sie fest.»
2. На льду Эмили шатается: «Huch! Das Eis ist glatt!» Хайке: «Schaut mal, ein Pinguin! Der hilft beim Fahren.» Изабель: «Den Pinguin will ich!» — «Emily will den Pinguin auch. Aber es gibt nur einen.» **Карточки:** «Emily nimmt Isabel den Pinguin weg.» / «Die beiden wechseln sich ab.» — Эмили: «Erst du, dann ich. Eine Runde!» — «Okay! Abgemacht!»
3. **Круги.** Нажимаем на пингвина — круг Изабель, круг Эмили, круг Изабель (едут овалом: спереди вправо, сзади влево, дальше — меньше), считаем 1–3.
4. Абиха падает и сидит на льду: «Hilfe! Ich komme nicht hoch!» — Эмили протягивает руку: «Komm, ich helfe dir! Halt dich an mir fest!» — нажать на Абиху, она встаёт: «Danke, Emily!»
5. **Конфликт.** Сзади появляются мама с малышом. Пауль: «Platz da! Ich bin der Schnellste!» — мчится и задевает Эмили. Шаг 1: «Paul, fahr bitte langsam!» — «Haha!», мчится к малышу — **шаг 2** (громко, Пауль отъезжает): «Langsam! Hier sind kleine Kinder.» — «Okay, okay. Ich fahre langsam.»
6. **Неправа Эмили.** Её очередь с пингвином — поехала быстро и не смотрела: «Ups! Emily passt nicht auf und stößt gegen Isabel.» Изабель садится на лёд — «Entschuldigung! Alles okay?» — «Ja, alles okay. Nichts passiert.»
7. **Финал.** «Ich kann schon allein fahren!» — Эмили отдаёт пингвина Изабель; «Tipp auf Emily! Sie fährt eine Runde ganz allein.» — круг сама. Хайке: «Toll, Emily! Du fährst ja ganz allein!»

**Лестница:** шаг 1 → шаг 2 (Пауль). **Счёт:** 1–3 (круги). **Новое:** попросить взрослого о помощи (kannst du mir bitte …?), договориться по очереди, помочь упавшему, попросить ехать медленнее, извиниться и спросить «Alles okay?», гордость «Ich kann schon allein …».
**Кусочки:** «Heike, … | kannst du mir bitte … | die Schlittschuhe … | zumachen?», «Huch! | Das Eis ist glatt!», «Erst du, … | dann ich. | Eine Runde!», «Komm, … | ich helfe dir! | Halt dich an mir fest!», «Paul, … | fahr bitte langsam!», «Langsam! | Hier sind … | kleine Kinder.», «Entschuldigung! | Alles okay?», «Ich kann schon … | allein fahren!»
**Заглушки:** нет — все позы настоящие (Gemini 19.12): emily_{reach,give,hurt,sorry,hips}_win, abiha_sit_out, isabel_{angry,laugh,sorry,sit}_win, paul_{laugh,sorry}_win, sommer_crouch_win. Коньки, лезвия, пингвин-помощник, мама с малышом — кодом.

## Уровень 57 «Fasching» — готов

**Где:** группа в садике украшена к карнавалу (флажки, шарики, конфетти), в середине — открытый сундук с костюмами. Слева направо Изабель, Пауль, Абиха, Эмили, справа Хайке.
**Что происходит:**
1. **Костюмы по описанию.** «Heute ist Fasching in der Kita! Alle Kinder verkleiden sich.» Хайке: «Hier ist die Verkleidungskiste! Emily, hilfst du beim Aussuchen?» В сундуке шесть вещей: корона, пиратская шляпа, пожарная каска, кошачьи ушки, шляпа волшебника и маска монстра. Изабель: «Ich bin eine Prinzessin! Was brauche ich?» — нажимаем корону, она летит Изабель на голову («Juhu!»). Абиха: «Und ich bin eine Piratin!» — шляпа с черепом. Пауль: «Ich bin ein Feuerwehrmann! Tatütata!» — каска. Хайке: «Und du, Emily? Es hat spitze Ohren und macht Miau.» — ушки на ободке, на щеках появляются усы: «Ich bin eine Katze! Miau!» (костюмы нарисованы кодом поверх картинок и поворачиваются вместе с головой в каждой позе).
2. **Страшная маска.** Пауль достаёт из сундука маску монстра, рычит на Изабель: «Grrr! Ich bin ein Monster! Ich fresse euch alle!» — Изабель дрожит: «Hilfe! Ich habe Angst!» Эмили: «Paul, Isabel hat Angst. Nimm bitte die Maske ab.» — Пауль снимает маску: «Oh. Entschuldigung, Isabel! Das war nur Spaß.» — «Ach so. Okay!»
3. **Серпантин по цветам.** «Jetzt hängen wir Luftschlangen auf! Hör gut zu und tipp auf die richtige Farbe.» — «Rot!», «Gelb!», «Blau!» — нажимаем рулон, лента разворачивается под потолком, считаем 1–3.
4. **Насмешка.** Пауль: «Haha! Eine Katze! Katzen sind doof!» — Эмили грустно. «Oh, das tut weh. Sag es Paul mit fester Stimme!» **Шаг 2** (громко): «Das ist nicht nett. Ich finde mein Kostüm schön.» — «Okay. Entschuldigung, Emily.»
5. **Полонез.** «Jetzt machen wir eine Polonaise! Die Katze ist vorne. Dahinter kommt die Prinzessin!» — нажимаем детей по порядку: принцесса, «Dann kommt die Piratin!», «Und zum Schluss der Feuerwehrmann!» — паровозик под музыку уезжает за край экрана и возвращается с другой стороны, Хайке хлопает.
6. **Pfannkuchen (Berliner).** «Schaut mal, ich habe Pfannkuchen (Berliner) mitgebracht! Emily, zählst du sie?» — считаем 1–6. «Jedes Kind bekommt einen. Emily, verteilst du sie?» — нажимаем на друзей, Эмили: «Das ist für dich!», каждый благодарит; «Und einer für dich, Heike!» — «Oh, danke schön! Mmm, lecker!»; «Einer ist noch übrig. Den teilen wir!» — последний делится на четыре кусочка, всем детям.
7. «Jetzt tanzen alle!» — танец, «Fasching ist toll!»

**Лестница:** маска — шаг 1 (вежливо); насмешка — шаг 2 (твёрдо, T.firm). **Счёт:** 1–3 (ленты), 1–6 (Pfannkuchen (Berliner)). **Новое:** костюмы (Krone, Piratenhut, Feuerwehrhelm, Katzenohren), заступиться за испуганную подругу, не дать себя высмеять, цвета, слушать порядок (vorne, dahinter, zum Schluss), делить поровну.
**Кусочки:** «Ich bin … | eine Katze! | Miau!», «Paul, … | Isabel hat Angst. | Nimm bitte … | die Maske ab.», «Das ist nicht nett. | Ich finde … | mein Kostüm schön.», «Und einer … | für dich, Heike!», «Einer ist … | noch übrig. | Den teilen wir!», «Fasching … | ist toll!»
**Позы:** все настоящие (Эмили грустит — sad, даёт — give, смеётся — laugh; Пауль смеётся/извиняется — laugh/sorry; Изабель боится — scared; Хайке ставит поднос — give, хлопает — clap). Заглушек нет. Костюмы на головах — таблица HEAD в уровне (для новых поз её надо дополнить).

## Уровень 58 «Ich bin krank» — готов

**Где:** дома, в комнате Эмили (зима за окном). Эмили сидит в кровати под одеялом, на шее красный шарф. Слева корзинка Тео и коврик, где играет Марк, на стене календарь недели (5 столбиков Mo–Fr: цвет дня сверху, после прожитого дня — наклейка-рожица: больная → получше → весёлая → солнышко), справа тумбочка (градусник, платки, чай) и мусорка. Взрослых в кадре нет — за маму говорит ведущая. Дни меняются ночью: экран темнеет, луна, утром «Ein neuer Tag! Tipp auf den Kalender!» — рамка переезжает на следующий день, Эмили называет его.
**Что происходит:**
1. **Понедельник.** «Oh je! Emily ist krank. Sie bleibt heute zu Hause im Bett.» Календарь светится — «Heute ist Montag.» «Mama misst Fieber. Tipp auf das Thermometer und zähl bis zehn!» Градусник у Эмили под мышкой, вверху табличка-градусник с клетками 1–10: каждое нажатие зажигает клетку, Эмили считает. «Piep, piep! Emily hat Fieber. Mama fragt: Was tut dir weh?» — «Ich habe Halsschmerzen.»
2. Эмили дрожит: «Mir ist kalt.» — «Tipp auf die Decke!» — одеяло натягивается до подбородка, Эмили смеётся.
3. **Чих.** «Oh! Emily muss niesen. Wohin niest sie? Tipp auf ein Bild!» В облачке две картинки: брызги летят на Марка / нос в сгибе локтя. На Марка — «Nein! Dann wird Mark auch krank. Wir niesen in den Ellenbogen.» Правильно — «Hatschi!» и «Ich niese in den Ellenbogen.» Потом «Und jetzt die Nase putzen! Tipp auf die Taschentücher!» — Эмили сморкается, платок летит в мусорку.
4. **Вторник.** Марк прибегает с мячом: «Emmi, spielen!» и тянет руки обниматься. «Mark will kuscheln und spielen. Aber Emily ist krank!» Шаг 1 (ладонь вперёд): «Mark, nicht so nah. Ich bin krank.» — «Mark auch!» — лезет на кровать. **Шаг 2** (громко, Марк отшатывается): «Ich will dich nicht anstecken. Später spielen wir!» Марк грустит и уходит, Эмили машет ему.
5. **Среда.** Марк приходит с мишкой и сам останавливается подальше: «Emmi! Teddy! Für dich!» — мишка летит Эмили на одеяло. «Danke, Mark! Das ist lieb.» Марк смеётся.
6. **Четверг.** «Theo bringt Emily seine Spielsachen. Tipp auf Theo und zähl!» Тео убегает и возвращается с игрушкой в зубах (утка, теннисный мячик, кольцо, косточка) — игрушка прыгает на одеяло, считаем 1–4. Тео ложится у кровати.
7. **Пятница.** «Freitag!» Снова градусник до 10 — табличка зелёная, в конце рожица-улыбка. Шарф долой, Эмили выпрыгивает из кровати: «Ich bin wieder gesund!» (в календаре солнышко). Прибегает Марк — «Komm, Mark! Jetzt spielen wir!» — Марк: «Ja!», Тео лает, все прыгают. «Super! Emily hat gesagt, was ihr wehtut. Sie hat in den Ellenbogen geniest und Mark nicht angesteckt.»

**Лестница:** шаг 1 → шаг 2 (Марк). **Счёт:** 1–10 (градусник, два раза), 1–4 (игрушки Тео), дни недели Montag–Freitag. **Новое:** сказать, что болит (Halsschmerzen, Mir ist kalt), гигиена (чихать в локоть, платок — в мусорку), беречь младшего («nicht so nah», «nicht anstecken»), поблагодарить за заботу, дни недели.
**Кусочки:** «Ich habe … | Halsschmerzen.», «Ich niese … | in den Ellenbogen.», «Mark, nicht so nah. | Ich bin krank.», «Ich will dich … | nicht anstecken. | Später … | spielen wir!», «Danke, Mark! | Das ist lieb.», «Komm, Mark! | Jetzt spielen wir!»
**Заглушки:** в таблице POSE: Эмили «держится за горло» — пока просто грустная (emily_sad_shoes), «чихает в локоть» — удивлена (emily_surprised; локоть нарисован в облачке), «сморкается» — рука у лица (emily_think); Марк «тянется обниматься» и «протягивает мишку» — «идёт» с вытянутыми ручками (mark_walk). Марк смеётся/машет — домашние картинки уровней 0–12 подставлены по пути (в art/race_img.json mark_laugh/mark_wave — Марк на беговеле).

## Уровень 59 «Bücherei» — готов

**Где:** детская библиотека: стеллажи с корешками, лампы, в середине полка с книгами обложками вперёд (ракета, лев, замок, динозавр, рыбка, машина). Потом — уголок с ящиками для вернувшихся книг, стойка выдачи (библиотекарь нарисована кодом, без голоса) и дом Эмили. Герои: Эмили, Абиха, Изабель, Пауль, Хайке; дома — Марк и Тео.
**Что происходит:**
1. **Говорим тихо.** «Heute geht die Kita in die Bücherei. Hier gibt es ganz viele Bücher!» Хайке (палец вверх): «Psst! In der Bücherei sprechen wir leise. Sagt es mal ganz leise!» — Эмили шёпотом: «Hier sprechen wir leise.» (громко не засчитывается — «Psst! Leiser!»). Все фразы Эмили в библиотеке — шёпотом.
2. **Книга по картинке.** Абиха: «Ich mag Tiere. Wo ist ein Buch mit Tieren?» — нажимаем книгу со львом, она летит Абихе, Абиха садится читать. Пауль: «Und ich will ein Buch mit Autos!» — книга с машиной. «Und Emily? Sie mag Dinos. Wo ist das Dino-Buch?» — Эмили берёт книгу с динозавром.
3. **Одна книга на двоих.** Изабель хватает ту же книгу: «Das Dino-Buch will ich auch!» — карточки: «Emily zieht fester am Buch.» (мягко неверно: «Oh nein! So geht das Buch kaputt. Noch mal!») / «Emily fragt: Wollen wir zusammen lesen?» → шёпотом «Wollen wir das Buch zusammen anschauen?» — «Ja! Zusammen ist es schöner.» Садятся на стульчики, книга раскрыта между ними.
4. **Пауль шумит.** Пауль бегает с книгой: «Brumm, brumm! Ich bin ein Rennauto! Juhu!» — Эмили подходит и шёпотом твёрдо: «Psst, Paul! Hier ist es leise.» — «Oh! Entschuldigung. Ich spiele leiser.» — Пауль садится читать.
5. **Раскладываем книги.** Хайке: «Hier sind Bücher zurückgekommen. Wer hilft beim Einräumen?» — «Ich helfe dir!» Три ящика с картинками (лев, машина, динозавр), на тележке книги: «Jedes Buch kommt in die Kiste mit dem gleichen Bild.» — нажимаем нужный ящик, считаем 1–5. **Ошибка Эмили:** третью книгу (динозавр) она второпях кладёт к машинам. Абиха: «Emily, das ist ein Dino-Buch. Das gehört nicht zu den Autos!» — нажимаем правильный ящик: «Oh, das gehört hierhin.»
6. **Берём книгу домой.** «Das Dino-Buch nehmen wir mit nach Hause. Kommt, wir gehen zur Ausleihe!» У стойки Эмили сама говорит библиотекарю: «Ich möchte das Buch ausleihen, bitte.» Хайке: «Hier ist unser Büchereiausweis. Tipp darauf!» — билет к сканеру — «пип», книга к сканеру, штамп. «Piep! Das Buch ist ausgeliehen. In drei Wochen bringen wir es zurück.» — «Danke schön!»
7. **Дома.** «Komm, Mark! Wir lesen zusammen.» — «Mark will die Dinos sehen. Tipp auf das Buch und blättere um!» — три разворота (тираннозавр и стегозавр, длинношей и птеродактиль, яйца и малыш-динозавр), Марк: «Da!»

**Лестница:** шёпот (T.soft) вместо громкости: «Psst, Paul! Hier ist es leise.» **Счёт:** книги 1–5. **Новое:** Bücherei, ausleihen, Büchereiausweis, тихий голос, «давай вместе» вместо «тянуть», признать свою ошибку («Oh, das gehört hierhin.»), сортировка по картинке.
**Кусочки:** «Hier sprechen wir … | leise.», «Wollen wir … | das Buch … | zusammen anschauen?», «Psst, Paul! | Hier ist es leise.», «Oh, … | das gehört hierhin.», «Ich möchte … | das Buch ausleihen, … | bitte.», «Komm, Mark! | Wir lesen zusammen.»
**Позы:** настоящие: Эмили тянется к полке (reach), держит книгу (give), сидит на стульчике (sit); Изабель тянет книгу (pull), сидит (sit); Пауль бегает (walk), извиняется, сидит; Абиха читает на стульчике (sitchair), показывает (give); Хайке «тсс» (warn), даёт билет (give). **Заглушка:** Эмили «Psst» с пальцем у губ — стоит (emily_psst_shoes нет).

## Уровень 60 «Bus fahren» — готов

**Где:** зимний Берлин, идёт снег. Остановка: павильон со скамейкой, знак остановки (жёлтый круг с зелёным значком автобуса, табличка с цифрой 5), за дорогой разноцветные дома с заснеженными крышами. Потом салон жёлтого автобуса, в конце — остановка у парка (ели в снегу, ворота с медвежонком). Герои в зимней одежде: Эмили, Абиха, Пауль, Изабель, Хайке в пальто. Водитель, мужчина в дверях и бабушка нарисованы кодом; бабушка говорит голосом ведущей.
**Что происходит:**
1. «Die Kita macht einen Ausflug. Alle warten an der Haltestelle auf den Bus.» Хайке: «Wir fahren mit dem Bus Nummer fünf. Passt gut auf!» Абиха дрожит: «Brr! Mir ist kalt.»
2. **Автобусы по номерам.** Подъезжают по очереди автобусы с номерами 1, 2, 3, 4, 5 на табло: «Da kommt ein Bus! Tipp auf den Bus! Welche Nummer hat er?» — нажимаем, Эмили называет номер (счёт 1–5), чужие автобусы сигналят и уезжают. Пятый — наш: «Unser Bus kommt!» Изабель: «Jaaa!»
3. **Сначала выйти.** Средняя дверь открывается: «Die Tür geht auf. Ein Mann will aussteigen.» Пауль: «Ich will als Erster rein!» — встаёт в дверях, мужчина не может выйти. Шаг 1 (ладонь): «Paul, nicht drängeln!» — Пауль толкается дальше. **Шаг 2** (громко, Пауль отшатывается от голоса): «Erst aussteigen lassen!» — «Na gut.» Мужчина выходит. Хайке: «Richtig, Emily! Erst aussteigen, dann einsteigen.» Все садятся в автобус.
4. **Салон.** Дети сидят на синих сиденьях, Хайке стоит у двери. «Wir fahren fünf Haltestellen. Zählt mit!» За окнами едет город; на остановке в окне появляется знак — «Der Bus hält. Tipp auf das Schild und zähl!», Эмили считает, на табло под потолком загораются кружки 1–5.
5. **Место бабушке.** На второй остановке входит бабушка с палочкой: «Eine Oma steigt ein. Aber alle Plätze sind besetzt. Was sagt Emily?» Эмили встаёт и протягивает руку к сиденью: «Möchten Sie sich setzen?» (на «Sie»!) — «Danke, wie nett!» Бабушка садится.
6. **Держимся.** Хайке: «Emily, halt dich gut fest! Der Bus fährt gleich los.» — «Wo kann Emily sich festhalten? Tipp darauf!» — нажимаем петлю, Эмили берётся рукой: «Ich halte mich fest.» Автобус трогается рывком — Хайке качает, Эмили стоит.
7. **Кнопка «стоп».** После четвёртой остановки: «Die nächste Haltestelle ist unsere. Emily, drück bitte auf den Stopp-Knopf!» — красная кнопка на поручне загорается: «Wir müssen hier aussteigen.» Пятая остановка.
8. **У парка.** Все выходят, Эмили машет водителю: «Danke schön!» — водитель машет в ответ, гудит и уезжает. Хайке: «Toll gemacht, Kinder! Und Emily hat der Oma geholfen.» Все прыгают. «Super! Emily hat gesagt: Erst aussteigen lassen! Sie hat der Oma ihren Platz gegeben und sich gut festgehalten.»

**Лестница:** шаг 1 → шаг 2 (Пауль). **Счёт:** 1–5 (номера автобусов), 1–5 (остановки, табло). **Новое:** правила в автобусе (не толкаться, сначала дать выйти, держаться, нажать «стоп»), вежливость со взрослыми на «Sie», уступить место, спасибо водителю.
**Кусочки:** «Erst aussteigen … | lassen!», «Möchten Sie … | sich setzen?», «Wir müssen hier … | aussteigen.»
**Заглушки:** Пауль «протискивается к двери» — пока топает ногой (paul_angry_win), отмечено STUB в таблице POSE. Остальные позы настоящие: Эмили протягивает руку (emily_give_win), держится за петлю (emily_reach_win), руки в боки на шаге 2 (emily_hips_win); все дети сидят по-настоящему (*_sit_win / abiha_sit_out), ноги прячутся за спинками сидений; Абиха мёрзнет (abiha_cold_out); Пауль смущён (paul_sorry_win). Голоса водителя нет; бабушка — голосом ведущей.

## Итог сессии 19.12 (локально на Маке)

- **Картинки из Gemini** (подписка Pro, Chrome): 7 листов поз + 2 листа лиц — `for_gemini/out/*.jpg`. Нарезка `tools/cut_gemini.py`, в игру — `tools/gemini_game.py` (масштаб подогнан под старые картинки, ключи в `art/talk_img.json`).
  - Эмоции: Пауль (злится, плачет, тянет, даёт, извиняется, хохочет, спиной, замер), Изабель (то же + обиделась, испугалась), Эмили в садике (Stopp, руки в боки, извиняется, плачет, с палочкой, балет, думает, мёрзнет).
  - Зимний наряд `win` (шапка, шарф, варежки): Эмили (стоит, говорит, машет, идёт, бежит, прыгает, Stopp, сидит; моргает и говорит ртом), Пауль и Изабель (стоит, говорит, машет, идёт), Хайке в пальто (стоит, говорит, машет, присела). Абиха в пуховике — новые позы для прежнего `out` (бежит, сидит, толкает, присела и др.).
- **Заглушки заменены:** слёзы кодом → настоящие позы «плачет» в уровнях 24, 26, 34, 35, 36, 44, 54; Пауль спиной (25) и хохочет (50); Хайке в пальто (43); в зимних 46, 47, 51 — настоящая зимняя одежда. Шаг 3 «Stopp» (js/firm.js) сам берёт позу stopp, шаг 2 — «руки в боки», если они есть.
- **Новые уровни:** 45 Plätzchen backen, 46 Schneemann, 47 Schlittenfahren, 48 Weihnachtsbaum, 51 Regentag, 52 Wichteln — озвучены Chatterbox; на карте теперь уровни 0–54.
- **Автопроход на Маке:** настоящий микрофон в безголовом Chromium зависал — в `tools/autoplay.js` искусственный микрофон; автопроход умеет и мини-игры (`node tools/autoplay.js m6 m7`). Сервер для проверок — порт 8766 (8765 на Маке занят другим проектом).
- **Вторая волна картинок (вечер 19.12):** ещё 8 листов Gemini — эмоции в зимней одежде (Пауль, Изабель, Эмили), Изабель и Пауль в санках, Эмили в садике (даёт, разочарована, смеётся, идёт, присела, тянется, утешает, сидит на стульчике), Абиха (плачет, грустит, извиняется, обиделась; в пуховике — мёрзнет, плачет; на стульчике, даёт, утешает, Stopp), Хайке (предупреждает, подметает веником, присела, спиной, поднимает ребёнка), Пауль и Изабель (несёт, нажимает кнопку, идёт, сидит на стульчике), Эмили в куртке (плачет, извиняется, Stopp, руки в боки). Все заглушки поз в уровнях 45–52 заменены; в 54 Абиха по-настоящему обижается и плачет, в 26 Эмили плачет в куртке.
- **Уровень 26:** на iPad мелки лежали внахлёст и нажатие попадало в соседний мелок — уровень не шёл дальше. Исправлено.
