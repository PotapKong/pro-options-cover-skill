# Sample Requests

## 1. Вертикальная Reels-обложка

Запрос:

```text
Сделай вертикальную Reels-обложку: «Как контролировать риск в опционах?». Стиль темный, премиальный, трейдерский. Без мелких описаний.
```

Команда:

```bash
python scripts/generate_image.py --format reels --title "Как контролировать риск в опционах?" --subtitle "Практика трейдера" --output output/risk-reels.png
```

## 2. Горизонтальный пост

Запрос:

```text
Сделай горизонтальный пост «Что посмотреть? Интервью с трейдерами». Используй 4 реальные скриншота выпусков.
```

Команда:

```bash
python scripts/generate_image.py --format horizontal --title "ЧТО ПОСМОТРЕТЬ?" --subtitle "Интервью с трейдерами" --screenshots "references/screenshots/ep1.png,references/screenshots/ep2.png,references/screenshots/ep3.png,references/screenshots/ep4.png" --output output/interviews.png
```

## 3. Квадрат

Запрос:

```text
Квадратная обложка: «3 ошибки новичка в опционах». Сделай дорого, темно, без казино и без обещаний заработка.
```

Команда:

```bash
python scripts/generate_image.py --format square --title "3 ошибки новичка в опционах" --output output/newbie-mistakes.png
```

## 4. YouTube thumbnail с Сэмом Шариповым

Перед запуском положите фото Сэма в `references/sam_sharipov/`.

Запрос:

```text
Сделай YouTube thumbnail с Сэмом Шариповым: «Опционы без иллюзий». Сохрани узнаваемость лица.
```

Команда:

```bash
python scripts/generate_image.py --format youtube --title "Опционы без иллюзий" --subtitle "Сэм Шарипов" --with-sam true --output output/sam-youtube.png
```

## 5. Подборка видео с 4 реальными скриншотами

Перед запуском положите 4 скриншота в `references/screenshots/`.

Запрос:

```text
Сделай подборку видео с 4 реальными скриншотами. Заголовок: «Что посмотреть?». Подзаголовок: «Интервью с трейдерами».
```

Команда:

```bash
python scripts/generate_image.py --format horizontal --title "ЧТО ПОСМОТРЕТЬ?" --subtitle "Интервью с трейдерами" --screenshots "references/screenshots/ep1.png,references/screenshots/ep2.png,references/screenshots/ep3.png,references/screenshots/ep4.png" --output output/video-selection.png
```
