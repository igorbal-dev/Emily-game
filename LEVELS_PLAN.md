# План новых уровней (2.11)

## Что уже есть (не трогаем)

| № | Название | Что происходит | Фразы / счёт |
|---|---|---|---|
| 0 | Hallo! | здороваемся, называем себя | Hallo, Tschüss; 1–3 |
| 1 | Verstecken | прятки дома: шкаф, диван, стол, коробка | unter, hinter, in; до 10 |
| 2 | Spielplatz | знакомство с Изабель и Паулем, прятки на площадке | Darf ich mitspielen?; до 10 |
| 3 | Bäckerei | пекарня: заказ, число, оплата | … bitte. Danke!; +1, деньги |
| 4 | Geburtstag | подарок, 6 свечей, торт на четверых | Alles Gute!; 6, делить |
| 5 | Sandkasten | делимся лопаткой, «больше / поровну» | Wir können teilen |
| 6 | Kita-Morgen | утро в садике: туфли, крючок, руки, завтрак | Guten Morgen!; пары |
| 7 | Eisdiele | очередь, мороженое, цвета, оплата | rosa, rot, lila; Ich war zuerst da |
| 8 | Kita-Weg | светофор, машины | Rot heißt stehen |
| 9 | Aufräumen | уборка с Марком по цветам | Gib mir bitte…; 3+3+3 |
| 10 | Obstmarkt | рынок, фрукты, «сколько осталось» | der Apfel; минус один |
| 11 | Ballspiel | бросаем мяч, зовём Марка | Fang! Spiel mit!; до 7 |
| 12 | Turnen | спортзал с Хайке, команды | Alle springen!; до 5 |
| 13 | Wer ist dran? | очередь на качели и горку, извиняемся | Darf ich…? Du zuerst! |
| 14 | Zu Besuch bei Paul | в гостях у Пауля, вежливость со взрослой | Guten Tag! Ja, bitte. |
| 15 | Im Supermarkt | список покупок, спросить продавца, заплатить | Wo ist…? |
| 16 | Ich brauche Hilfe | садик: просим помощи, жалеем друга, туалет | Kannst du mir helfen? |
| 17 | Neue Nachbarin | знакомство с Софией во дворе | Wie alt bist du? Und du? |
| 18 | Sofia kommt raus | кукла, любимые цвет/еда/музыка, балет | Ich esse gern … |
| 19 | Stopp! | Леон кидает песок, толкает, отбирает мяч у Марка, ломает замок | Stopp! Hör auf! |
| 20 | Wir spielen alle zusammen | «Nicht hauen!», зовём Хайке, чувства, мир | Ich bin traurig. |
| 21 | Abiha ist wieder da! | Абиха вернулась из отпуска | Wo warst du? |
| 22 | Wir spielen draußen | с Абихой: одеваемся, горка, качели, песочница, бег | Kannst du mich anschubsen? |
| 23 | Jahreszeiten | времена года, Николаус, горы | Ich mag den Winter am liebsten! |
| m1–m5 | мини-игры | гонки, Тео ловит косточки, догонялки, качели (счёт до 10), футбол | |

Уже были места: дом, площадка, песочница, пекарня, кафе-мороженое, улица, рынок, спортзал, магазин, гости, двор, группа садика.
Уже были конфликты: отобранный мяч, песок, толчок, сломанный замок, обзывание, «не играйте с Эмили» (Леон, 19–20); очередь на качели/горку (13), мороженое (7).
**Значит, в новых уровнях:** новые места (вечер с фонариками, сад садика с игрой, асфальт с мелками, зал для танцев, дом за настольной игрой, уголок «доктор»), новые игры по правилам и новые типы фраз — споры о правилах («Das gilt nicht!», «Du hast geschummelt!», «Du bist dran!»), «отдай мою вещь» по лестнице, принять и попросить прощения, договориться («Erst ich, dann du»).

Голоса — Chatterbox (образцы `tools/chatterbox/voices/`): ведущая `narr`, русская подсказка `narr_ru` (ru), Эмили `emily2`, Марк — Эмили +5 полутонов, Абиха `abiha2`, Изабель `isabel`, Пауль `paul`, Хайке `heike`.
Воспитательница во всех новых уровнях — **Хайке** (она уже есть в игре, картинки `sommer_*`). Duygu, Ivonne, Dominique, Anika в игре нет — без картинок и голоса не вводим (задание на картинки — `for_chatgpt/`).

**Лестница настойчивости** — общий код `js/firm.js`: шаг 1 обычный повтор; шаги 2–3 — `T.firm()`: нужно сказать громче (порог громкости), чем громче — тем дальше отступает обидчик; после 3 попыток игра всё равно идёт дальше; шаг 4 — позвать Хайке.

## Новые уровни — что сделано (2.11)

Сделаны 19 уровней: 24 Sankt Martin, 25 Ochs am Berg, 26 Kreide, 27 Stopptanz, 28 Memory mit Mark, 29 Seilspringen, 30 Arzt spielen,
31 Stille Post, 32 Ich sehe was, 33 Himmel und Hölle (Schnick Schnack Schnuck), 34 Mama-Papa-Kind («Du darfst nicht mitspielen!»),
35 Kastanien und Blätter, 36 Würfelspiel (проигрывать и выигрывать), 37 Kuscheltiertag (говорить перед группой, своё «нет»),
38 Feuer-Wasser-Sturm («не пускают»), 39 Kasperletheater, 40 Laufrad (до десяти — и меняемся), 41 Musikkreis («Das ist zu laut»), 42 Puzzle.
Идея 33 «Bauklötze» не делалась — похожа на 28 (Марк мешает). Подробности по каждому — `REPORT.md`.

Запас идей на следующие уровни (не повторяют сделанное): Garderobe — перепутали шапку («Das ist meine Mütze. Deine ist blau.»);
Fangen с правилом «кто водит» и «Ich brauche eine Pause»; Laubhaufen в дождь (Matschhose, лужи без Леона); Adventskalender (декабрь, счёт до 24);
Weihnachtsbasteln; Turnhalle-Hindernislauf (очередь и подбадривание «Du schaffst das!»).

## Исходный план идей

### 24 «Sankt Martin» — Laternenlauf (садик, вечер) — первым, к 11.11
- **Место:** группа садика (мастерим фонарики) → двор садика вечером, темно, шествие.
- **Игра/ситуация:** выбираем цвет фонарика (4 цвета, название = цвет на экране), зажигаем фонарики всем детям, идём шествием, говорим народный стишок «Laterne, Laterne, Sonne, Mond und Sterne!», в конце делим Weckmann (булочка-человечек), как Святой Мартин поделился плащом.
- **Конфликт:** Пауль хватает фонарик Эмили → **шаг 1** «Paul, gib mir bitte meine Laterne zurück.» → не помогло → **шаг 2** (громче) «Nein! Das ist meine Laterne!» → Пауль отдаёт. Потом у Пауля фонарик порвался: выбор картинкой (посмеяться / позвать идти вместе) → «Komm, wir gehen zusammen!» → мирятся «Wieder Freunde?» — «Ja!»
- **Счёт:** зажигаем 5 фонариков по одному (eins…fünf); 2 булочки на 4 детей — пополам, сколько половинок (4).
- **Кусочки:** «Paul, gib mir bitte … | meine Laterne zurück.» — НЕТ, «zurück» не отрываем → «Paul, | gib mir bitte meine Laterne zurück.»; «Nein! | Das ist meine Laterne!»; «Laterne, Laterne, … | Sonne, Mond und Sterne!»; «Komm, | wir gehen zusammen!»
- **Герои:** Эмили, Абиха, Пауль, Изабель, Хайке. **Не хватает:** Эмили/дети с фонариком в руке (фонарик рисуем кодом рядом с рукой), Пауль грустный/сердитый (заглушка — idle + слёзы).

### 25 «Ochs am Berg» (сад садика)
- **Игра:** считалочка «Ene, mene, muh, und raus bist du!» — Эмили сама «считает» детей пальцем (нажимаем на детей по словам), кто водит. Потом «Eins, zwei, drei — Ochs am Berg!»: водящий отворачивается, остальные крадутся; повернулся — все замирают. Эмили крадётся (жмём «шаг», пока водящий считает) и сама водит.
- **Конфликт (шаг 2):** Изабель шевельнулась, когда Эмили обернулась: «Isabel, du hast dich bewegt! Zurück zum Start!» — «Gar nicht!» — **шаг 2** громче «Doch! Ich habe es gesehen.» — «Na gut.» **Неправа Эмили:** побежала до конца счёта — Пауль: «Du bist zu früh losgelaufen!» → «Stimmt. Entschuldigung.» и шаг назад.
- **Счёт:** шаги до водящего (сколько шагов осталось: 5→0), считалочка по словам.
- **Кусочки:** «Ene, mene, muh, … | und raus bist du!»; «Eins, zwei, drei … | Ochs am Berg!»; «Isabel, | du hast dich bewegt! | Zurück zum Start!»; «Doch! | Ich habe es gesehen.»; «Stimmt. | Entschuldigung.»
- **Герои:** Эмили, Изабель, Пауль, Абиха. **Не хватает:** дети спиной (водящий отвернулся — заглушка: зеркально + затемнение лица нельзя → ставим водящего к дереву «носом», заглушка — поворот без лица).

### 26 «Kreide» — рисуем мелками на асфальте (двор садика) — полная лестница до шага 4
- **Игра:** Эмили рисует мелками: выбираем мелок нужного цвета (жёлтый — солнце, синий — небо/вода, зелёный — трава), рисуем 5 лучей солнца (считаем).
- **Конфликт до шага 4:** Пауль берёт её розовый мелок → **1** «Paul, das ist meine Kreide. Gib sie mir bitte zurück.» → «Ich brauche sie aber!» → **2** «Nein! Frag bitte zuerst!» → Пауль наступает и растирает рисунок → **3** ладонь, громко «Stopp! Hör auf! Ich will das nicht!» → он хихикает и продолжает → **4** «Heike, Paul macht mein Bild kaputt!» → Хайке: «Paul, frag Emily, ob du mitmalen darfst.» → «Entschuldigung. Darf ich mitmalen?» → «Ja! Du kannst die blaue Kreide haben.»
- **Неправа Эмили:** берёт зелёный мелок Изабель без спроса → карточки (убежать с мелком / спросить) → «Entschuldigung. Darf ich die grüne Kreide haben?» — «Ja, klar!»
- **Кусочки:** «Paul, | das ist meine Kreide. | Gib sie mir bitte zurück.»; «Nein! | Frag bitte zuerst!»; «Stopp! | Hör auf! | Ich will das nicht!»; «Heike, | Paul macht mein Bild kaputt!» (kaputt не отрываем).
- **Герои:** Эмили, Пауль, Изабель, Хайке, Абиха (в конце рисует вместе).

### 27 «Stopptanz» (зал садика)
- **Игра:** своя весёлая музыка (синтезатор кодом, без чужих песен). Музыка играет — все танцуют, музыка стоп — все замирают. Эмили — «ди-джей»: жмёт паузу и смотрит, кто шевелится → тот выбывает. Сколько детей осталось (5→4→3…).
- **Конфликт (шаг 2):** Пауль шевелится и спорит: «Das gilt nicht! Die Musik war noch an!» — Эмили **шаг 2**: «Doch! Die Musik war aus. Das ist die Regel.»
- **Извинения в обе стороны:** Изабель в танце случайно толкает Эмили — «Entschuldigung!» — учим **принять**: «Schon gut!»; Эмили сама наступает Абихе на ногу — «Entschuldigung, Abiha! Tut es weh?» — «Nein, schon gut.»
- **Кусочки:** «Doch! | Die Musik war aus. | Das ist die Regel.»; «Entschuldigung, Abiha! | Tut es weh?»; «Schon gut!» — целиком.

### 28 «Memory mit Mark» (дома, ковёр)
- **Игра:** настоящий Memory: 6 пар карточек (Тео, мяч, яблоко, солнце, машинка, звёздочка) — переворачиваем по две, ищем пары. Очередь: «Ich bin dran!» / «Du bist dran!». В конце считаем пары и сравниваем, у кого больше.
- **Конфликт (шаг 3):** Марк хватает карточки и мешает → **1** «Mark, bitte nicht die Karten nehmen.» → **2** «Nein, Mark! Das ist mein Spiel.» → **3** «Stopp, Mark! Hör auf!» → Марк плачет → Эмили принимает его в игру: «Komm, Mark. Wir spielen zusammen. Du darfst umdrehen.»
- **Кусочки:** «Mark, | bitte nicht die Karten nehmen.» (отрицание вместе с глаголом); «Nein, Mark! | Das ist mein Spiel.»; «Komm, Mark. | Wir spielen zusammen.»

### 29 «Seilspringen» (двор садика)
- **Игра:** Эмили и Абиха крутят скакалку, Изабель прыгает, Эмили считает прыжки (до 10); потом прыгает Эмили — народная считалка «Teddybär, Teddybär, dreh dich um».
- **Конфликт (шаг 2):** Изабель дразнит «Du bist zu klein! Du kannst das nicht!» → **шаг 2** «Doch! Ich kann das!» (+ получается). Спор о счёте: «Ich habe zwanzig geschafft!» — «Nein, das stimmt nicht. Es waren sieben.»
- **Кусочки:** «Doch! | Ich kann das!»; «Nein, | das stimmt nicht. | Es waren sieben.»

### 30 «Arzt spielen» (уголок ролевых игр)
- **Игра:** Эмили — врач, пациенты — Пауль и Абиха: «Wo tut es weh?» — нажимаем больное место (живот, голова, рука, колено), пластырь, слушаем сердце (считаем удары).
- **Договориться (шаг 1):** Изабель тоже хочет быть врачом → «Wir können tauschen. Erst ich, dann du.» **Неправа Эмили:** взяла стетоскоп у Абихи → «Entschuldigung. Du kannst zuerst.»

### 31 «Stille Post» (круг на ковре)
- **Игра:** шёпотом передаём слово по кругу. Новое у микрофона: нужно **тихо** (громко — не засчитывается, «Psst! Flüstern!»). Слово искажается — смешно.
- **Конфликт (шаг 1–2):** Пауль кричит слово вслух — «Psst! Du musst flüstern!»

### 32 «Ich sehe was, was du nicht siehst» (группа садика)
- **Игра:** угадываем предмет по цвету (цвета точно совпадают с картинкой), потом Эмили загадывает сама.
- **Конфликт (шаг 2):** Пауль поменял загаданное — «Du hast geschummelt! Das war nicht rot.»

### 33 «Bauklötze» (дома с Марком) — запасная
- Марк ломает башню: шаги 1–3, счёт кубиков, строим вместе.

Проверка на повторы: ни одна идея не повторяет места+игру старых уровней (площадку с горкой/качелями/песочницей и очередь на них — не берём; Леон уже был задирой — новые конфликты с Паулем, Изабель, Марком).


## Уровни 43–54 (19.12)

| № | Название | Что происходит | Фразы / счёт |
|---|---|---|---|
| 43 | Garderobe | Раздевалка зимой: одеваемся по порядку (куртка, сапоги, шарф, шапка, варежки); Пауль по ошибке надел шапку Эмили — доказываем значком-сердечком; помогаем Абихе с молнией, просим помощи с варежкой | «Paul, das ist meine Mütze. Deine ist blau.», «Doch, Paul! Schau, da ist mein Zeichen!», «Kein Problem! Hier ist deine Mütze.», «Ja, ich helfe dir.», «Abiha, hilfst du mir bitte?» / пары 1–2, до 5 |
| 44 | Adventskalender | Группа в декабре: адвент-календарь из 24 мешочков — ищем числа, очередь Эмили открывать (Пауль лезет вперёд), делимся печеньем, утешаем Изабель, считаем дни до Рождества, зажигаем свечи на венке | «Ich bin dran!», «Paul, heute bin ich dran.», «Nein, Paul! Du warst gestern dran. Heute bin ich dran.», «Eins für mich, eins für dich.», «Morgen bist du dran, Isabel!», «Advent, Advent, ein Lichtlein brennt!» / числа до 24, счёт до 6 |
| 45 | Plätzchen backen | Печём печенье: формочки по названию, Пауль забрал все формочки (шаги 1–2), горячий противень — подождать (таймер до 10), посыпка по цветам, Эмили нечаянно рассыпала посыпку Абихи — извиняется, делим поровну, одно печенье — Хайке | «Paul, darf ich bitte den Stern haben?», «Das ist nicht fair! Wir teilen.», «Wir müssen warten.», «Entschuldigung, Abiha! Das war keine Absicht.», «Jeder bekommt zwei. Das ist fair!», «Das ist für dich, Heike!» / до 7, до 10 |
| 46 | Schneemann | Двор садика в снегу: катаем шары и ставим по размеру, пуговицы-камушки, морковка из сугроба; Изабель кидает снежок в лицо (шаг 1 → шаг 3, правило «только по ногам»); Пауля не позвали — «Nein!», потом «Willst du die Nase machen?»; Эмили сбила шляпу — извинилась и помогла | Wollen wir einen Schneemann bauen? / Die große Kugel kommt nach unten. / Stopp! Hör auf! Das tut weh. / Schneebälle nur auf die Beine, okay? / Willst du die Nase machen? / Entschuldigung! Ich helfe dir. · счёт 1–3, 1–5 |
| 47 | Schlittenfahren | Снежная горка: тащим санки в гору (шаги), «Du zuerst, dann ich.», громко «Bahn frei!» — Пауль отходит, считаем спуски; Изабель садится на чужие санки (шаг 1 → шаг 2 «Dann frag bitte!») — едем вместе; забыли крикнуть — задели Пауля, извиняемся; чай из термоса | Komm, wir ziehen zusammen! / Du zuerst, dann ich. / Bahn frei! / Dann frag bitte! Nicht einfach nehmen. / Entschuldigung, Paul! Hast du dir wehgetan? / Möchtest du Tee? · счёт 1–6, 1–4 |
| 48 | Weihnachtsbaum | Наряжаем ёлку: шар по цвету и место oben / unten / in der Mitte; Пауль нечаянно разбил шар и плачет, Изабель ругает — утешаем, осколки не трогаем, зовём Хайке; считаем шары; звезда: просим Хайке поднять, договариваемся с Изабель (звезда — Эмили, свет — Изабель); огоньки, «O Tannenbaum» | «Die Kugel kommt nach oben.», «Isabel, das war keine Absicht.», «Nicht schlimm, Paul. Das kann passieren.», «Heike, eine Kugel ist kaputt!», «Heike, kannst du mich bitte hochheben?», «Ich hänge den Stern auf, und du machst das Licht an. Okay?», «Frohe Weihnachten!» / до 6, до 8 |
| 49 | Fangen | Двор садика: считалка «Ich und du, Müllers Kuh», домик у дерева, Пауль толкается и не даёт отдохнуть, спор «не задел!», Абиха упала | «Frei!», «Nicht schubsen! Nur antippen.», «Stopp, ich brauche eine Pause!», «Doch, Isabel. Ich habe es gesehen.», «Hast du dir wehgetan?» / до 5, 3 глотка |
| 50 | Hindernislauf | Спортзал: полоса препятствий (über / durch / unter), очередь, Абиха боится скамейки и падает — Пауль смеётся, Эмили заступается; потом Пауль сам застревает в туннеле | «Du schaffst das, Abiha!», «Ich halte deine Hand.», «Hör auf zu lachen! Das ist nicht nett.», «Versuch es noch mal!» / 5 обручей, 4 медали |
| 51 | Regentag | Дождливый день: вещи для дождя, прыгаем по лужам, зонт на двоих с Абихой; Изабель брызгает (шаг 2 «Spritz in die Pfütze, nicht auf mich!»); спасаем червяка от Пауля — в траву; радуга по цветам | Ich brauche Gummistiefel. / Komm unter meinen Schirm! / Isabel, hör bitte auf. / Der Regenwurm lebt. · счёт 1–6 |
| 52 | Wichteln | Подарки в садике перед Рождеством: раздаём по описанию (groß/klein + Farbe); Пауль трясёт чужой подарок (шаг 2 «Leg es bitte zurück. Wir machen alle zusammen auf.»); угадываем по форме, открываем на «eins, zwei, drei»; носки — «Danke schön!», «Das freut mich!»; Изабель «unfair» → делится наклейками | Das ist für dich, Paul! / Bitte nicht aufmachen. / Klein ist auch schön. / Danke schön! / Frohe Weihnachten! · счёт 1–4, 1–6 |
| 53 | Mittagessen | Обед в садике: накрываем стол, Tischspruch, брокколи (отказаться вежливо или попробовать), добавка; Пауль берёт чужой десерт (шаг 2 → «Frag Heike!»); Эмили пролила воду — извинилась и вытерла | Nein, danke. / Nur ein bisschen, bitte. / Kann ich bitte noch mehr haben? / Guten Appetit! · счёт 1–4 |
| 54 | Streit | Ссора двух лучших подруг из-за одного блестящего карандаша: «Du bist nicht mehr meine Freundin!»; чувства словами, три вдоха, не говорить плохо о подруге, помириться, меняться по очереди, из каракули — радуга | Das macht mich traurig. / Es tut mir leid. / Wollen wir uns wieder vertragen? / Friede, Freude, Eierkuchen! / Wir wechseln uns ab. · счёт 1–5 |
| 55 | Vögel füttern | Сад садика зимой: корм в кормушку (4 ложки), 3 мейзенкнёделя на ветку; шёпотом «Psst! Ganz leise.»; птицы по приметам (Meise, Spatz, Amsel, Rotkehlchen); Эмили побежала — птицы улетели, «zu schnell»; считаем 8 птиц; Пауль со снежком (шаг 1 → шаг 2 «Lass die Vögel in Ruhe!») — зовём сыпать корм | Der Vogel hat Hunger! / Psst! Ganz leise. / Ich sehe eine Meise! / Oh, das war zu schnell. Jetzt bin ich leise. / Nein! Lass die Vögel in Ruhe! / Willst du auch Futter streuen? · счёт 1–4, 1–3, до 8 |
| 56 | Eislaufen | Каток в парке: находим розовые коньки, «Heike, kannst du mir bitte die Schlittschuhe zumachen?»; один пингвин на двоих (карточки) — «Erst du, dann ich. Eine Runde!», считаем круги; Абиха упала — помогаем встать; Пауль носится (шаг 1 → шаг 2 «Langsam! Hier sind kleine Kinder.»); Эмили толкнула Изабель — извиняется; «Ich kann schon allein fahren!» | Heike, kannst du mir bitte die Schlittschuhe zumachen? / Erst du, dann ich. Eine Runde! / Komm, ich helfe dir! Halt dich an mir fest! / Paul, fahr bitte langsam! / Entschuldigung! Alles okay? / Ich kann schon allein fahren! · счёт 1–3 |
| 57 | Fasching | Карнавал в группе: костюмы по описанию (Krone, Piratenhut, Feuerwehrhelm, Katzenohren — кодом на голове); Пауль в маске пугает Изабель — просим снять; серпантин по цветам; Пауль смеётся над костюмом — шаг 2; полонез по порядку; Pfannkuchen (Berliner) считаем и делим; танец | Ich bin eine Katze! Miau! / Paul, Isabel hat Angst. Nimm bitte die Maske ab. / Das ist nicht nett. Ich finde mein Kostüm schön. / Den teilen wir! / Fasching ist toll! · счёт 1–3, 1–6 |
| 58 | Ich bin krank | Эмили болеет дома неделю (Mo–Fr по календарю): градусник до 10, «Ich habe Halsschmerzen.», «Mir ist kalt.», чих в локоть и платок; Марк лезет обниматься (шаг 1 → шаг 2 «Ich will dich nicht anstecken.»), приносит мишку; Тео носит игрушки; в пятницу здорова | Heute ist Montag. / Ich habe Halsschmerzen. / Ich niese in den Ellenbogen. / Mark, nicht so nah. Ich bin krank. / Danke, Mark! Das ist lieb. / Ich bin wieder gesund! · счёт 1–10, 1–4 |
| 59 | Bücherei | Поход в детскую библиотеку: говорим шёпотом (T.soft); книги по картинке на обложке (Tiere, Autos, Dinos); Изабель хочет ту же книгу — карточки, «Wollen wir das Buch zusammen anschauen?»; Пауль шумит — шёпотом «Psst, Paul! Hier ist es leise.»; раскладываем книги по ящикам 1–5, ошибка Эмили «Oh, das gehört hierhin.»; «Ich möchte das Buch ausleihen, bitte.»; дома читаем с Марком | Hier sprechen wir leise. / Wollen wir das Buch zusammen anschauen? / Psst, Paul! Hier ist es leise. / Oh, das gehört hierhin. / Ich möchte das Buch ausleihen, bitte. · счёт 1–5 |
| 60 | Bus fahren | Поход садика на автобусе по зимнему Берлину: считаем автобусы по номерам 1–5; Пауль лезет в дверь (шаг 1 «Paul, nicht drängeln!» → шаг 2 «Erst aussteigen lassen!»); считаем остановки; уступаем место бабушке на «Sie»; держимся за петлю; кнопка «стоп»; спасибо водителю | Unser Bus kommt! / Erst aussteigen lassen! / Möchten Sie sich setzen? / Ich halte mich fest. / Wir müssen hier aussteigen. / Danke schön! · счёт 1–5, 1–5 |

Все уровни 0–60 готовы (19.12). Задания последних: docs/agents/LEVELS_TODO.md (45–52), docs/agents/LEVELS_TODO_2.md (55–60).
