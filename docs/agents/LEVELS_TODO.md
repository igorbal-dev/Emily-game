# Недоделанные уровни (19.12) — задания для помощников

Общие правила: `docs/agents/BRIEF.md` (совместная работа нескольких помощников в одной папке) и `docs/agents/NEWLEVEL.md` (требования к уровню, meta-файл).
Состояние: l45, l46, l47, l51 — черновики (файлы есть, l47 и l51 уже проходились автопроходом, l45 падал с ошибкой «Cannot access 'p' before initialization»);
l48 и l52 — ещё не начаты. meta-файлы класть в `docs/meta/lNN.json`.

Грабли, найденные соседями:
- общий код расширяет зону нажатия светящегося предмета на 45% (`.tapme:not(.char)::after{inset:-45%}`) — тесно стоящим предметам ставить класс `tight`, иначе нажатие попадает в соседний предмет и уровень «зависает»;
- светящийся предмет поднимается до z-index 60 — то, что лежит на нём, пропадает (делать нажимаемым и то, что сверху, или поднимать героя выше 60);
- не называть переменные верхнего уровня `top`, `name`, `status`, `parent` (конфликт с window.*);
- широкие позы героев теперь не сжимаются, в садике Эмили не «надевает» куртку (это уже в js/talk.js, локальный fitPoses не нужен).

## 45 «Plätzchen backen» — печём рождественское печенье в садике (черновик есть)
Кухня/стол в группе. Эмили, Пауль, Абиха, Хайке. Формочки Stern/Herz/Mond/Tannenbaum («Ich nehme den Stern.»), считаем печенье на противне до 8–10.
Конфликт: Пауль забрал все формочки — шаг 1 «Paul, darf ich bitte den Stern haben?» → «Nein, ich brauche alle!» → шаг 2 (T.firm) «Das ist nicht fair! Wir teilen.» → «Okay. Hier, der Stern.» — «Danke!»
Безопасность: «Vorsicht, heiß!» — карточки (схватить / подождать) → «Wir müssen warten.», ждём со счётом. Посыпка по цветам. Неправа Эмили: рассыпала посыпку Абихи → «Entschuldigung, Abiha! Das war keine Absicht.» — «Nicht schlimm!». Финал: делим поровну, одно печенье Хайке: «Das ist für dich, Heike!»

## 46 «Schneemann» — лепим снеговика во дворе садика (черновик есть)
Снег, зимняя одежда `_out`. «Wollen wir einen Schneemann bauen?» Катаем три кома, ставим groß–mittel–klein («Die große Kugel kommt nach unten.»), пуговицы до 5, морковка.
Конфликт 1: Изабель кидает снежок в лицо — «Isabel, nicht ins Gesicht!» → шаг 3 с ладонью «Stopp! Hör auf! Das tut weh.» → «Entschuldigung.» → правило «Schneebälle nur auf die Beine!».
Конфликт 2: Пауль хочет сломать снеговика (его не позвали) — «Nein, Paul! Wir haben ihn zusammen gebaut.» → пригласить: «Willst du die Nase machen?». Неправа Эмили: сбила шапку снеговика Абихи → «Entschuldigung! Ich helfe dir.» Финал: «Unser Schneemann ist fertig!»

## 47 «Schlittenfahren» — санки с горки (черновик есть, проходится)
Тащим санки вверх (счёт шагов), перед спуском громко «Bahn frei!» (громкость по-доброму, Пауль отходит), «Du zuerst, dann ich.» с Абихой, считаем спуски.
Конфликт: Изабель садится на их санки — «Isabel, das ist unser Schlitten.» → шаг 2 «Dann frag bitte! Nicht einfach nehmen.» → «Darf ich auch mal fahren?» → «Komm, wir fahren zusammen!».
Неправа Эмили: не крикнула «Bahn frei!», задела Пауля → «Entschuldigung, Paul! Hast du dir wehgetan?» → «Nächstes Mal rufe ich: Bahn frei!». Финал: «Mir ist kalt.» → «Möchtest du Tee?» — «Ja, bitte!»

## 48 «Weihnachtsbaum» — наряжаем ёлку в группе (не начат)
Шары по цветам («eine rote Kugel»), места oben / unten / in der Mitte («Die Kugel kommt nach oben.»), считаем шары до 6–8, огоньки гирлянды.
«Нечаянно — не нарочно»: Пауль роняет и разбивает шар, плачет; Изабель: «Paul macht immer alles kaputt!» — карточки (ругать / утешить) → «Das war keine Absicht.», «Nicht schlimm, Paul. Das kann passieren.»; осколки не трогать — «Heike, eine Kugel ist kaputt!».
Звезда: «Heike, kannst du mich bitte hochheben?»; Изабель тоже хочет звезду — договориться: «Ich hänge den Stern auf, und du machst das Licht an. Okay?». Финал: «Frohe Weihnachten!», строчка «O Tannenbaum, o Tannenbaum, wie grün sind deine Blätter!» (народная).

## 51 «Regentag» — дождь, лужи, зонт на двоих, червяк (черновик есть, проходится)
Выбираем вещи для дождя («Ich brauche Gummistiefel.»), прыгаем по лужам (счёт), «Komm unter meinen Schirm!» Абихе.
Конфликт: Изабель брызгает — «Isabel, hör bitte auf. Ich werde nass!» → шаг 2 «Nein! Ich will das nicht. Spritz in die Pfütze, nicht auf mich!». Червяк: «Nein, Paul! Der Regenwurm lebt.» → переносим в траву. Финал: радуга, цвета.

## 52 «Wichteln» — подарки в садике перед Рождеством (не начат)
Раздаём подарки по описанию (groß/klein + цвет): «Das ist für dich, Paul!», считаем подарки.
Терпение: Пауль трясёт подарок Эмили — «Paul, das ist mein Geschenk. Bitte nicht aufmachen.» → шаг 2 «Nein! Leg es bitte zurück. Wir machen alle zusammen auf.» Открываем на «eins, zwei, drei!», угадываем по форме.
Благодарность: Эмили получила носки — карточки («Bäh!» / «Danke schön!»); Абихе нравится подарок Эмили: «Das gefällt mir!» — «Das freut mich!». Изабель: «Das ist unfair! Paul hat ein größeres!» — «Klein ist auch schön. Schau mal rein!» — внутри наклейки, Изабель делится.
