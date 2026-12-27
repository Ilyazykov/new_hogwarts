# Хогвартс из нового сериала в 3D

Сцена на three.js: замок и окрестности построены по кадрам сериала HBO. У каждого вида рядом показан кадр, с которым его сверяли.

## Как открыть

Онлайн: https://ilyazykov.github.io/new_hogwarts/

Открой `index.html` в браузере. Нужен интернет: three.js и шрифты грузятся из сети.

## Что где

- `index.html` - готовая страница
- `frames/` - кадры из сериала, имя файла совпадает с именем вида
- `src/` - из чего она собирается

## Как собрать

Нужны Python 3 и Node.js.

    cd src
    python3 build.py

`build.py` берёт `v33.html` и по очереди применяет правки: `court`, `gh`, `one`, `std`, `pier`, `stair`, `north`, `nav`. Группы и порядок видов заданы в `nav.py`, вид с севера и дорога - в `north.py`.

## Инструменты

Запускать из корня репозитория, нужен Google Chrome на Mac.

- `bash tools/all.sh` - снимает все виды и собирает их в `r_sheet.png`
- `bash tools/rv.sh winter-north north` - снимает один вид в `r_north.png`
- `bash tools/ui.sh r_ui 1440,800 day-lawn` - снимок вместе с меню
- `bash tools/clicks.sh` - нажимает все кнопки видов и печатает результат
- `node tools/fit_north.mjs`, `node tools/fit_sizes.mjs` - подгонка камеры «С севера» по башням на кадре
