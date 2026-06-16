# pro-options-cover-skill

Skill для генерации обложек проекта «Про опционы» в едином стиле: Reels, Telegram, VK, Дзен, YouTube thumbnails и горизонтальные/квадратные посты.

Ключевое правило: изображения генерируются только через OpenAI `gpt-image-2`. Если модель недоступна, skill должен вернуть ошибку и не подменять ее другой моделью.

## Что генерирует skill

- Темные premium trading/media poster covers.
- Реалистичные фоны: терминал, мониторы с графиками, рабочее место трейдера, затемненная Мосбиржа, биржевая студия.
- Крупную контрастную типографику без мелких описаний.
- Обложки с Сэмом Шариповым по реальным reference-фото.
- Подборки интервью и выпусков по реальным скриншотам.

## Установка

```bash
git clone https://github.com/<owner>/pro-options-cover-skill.git
cd pro-options-cover-skill
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
```

Заполните `OPENAI_API_KEY` в окружении или `.env`.

## Референсы

Фото Сэма Шарипова положите сюда:

```text
references/sam_sharipov/
```

Поддерживаемые форматы: `.png`, `.jpg`, `.jpeg`, `.webp`. Не кладите случайные похожие лица: skill должен сохранять узнаваемость реального эксперта.

Реальные скриншоты выпусков положите сюда:

```text
references/screenshots/
```

Skill не должен генерировать фейковые превью, менять лица на скринах или переписывать текст внутри скриншотов.

## Запуск генерации

```bash
python scripts/generate_image.py --format reels --title "Как контролировать риск в опционах?" --subtitle "Практика трейдера" --output output/risk-reels.png
```

С Сэмом Шариповым:

```bash
python scripts/generate_image.py --format youtube --title "Опционы без иллюзий" --subtitle "Сэм Шарипов" --with-sam true --output output/sam-youtube.png
```

Подборка с 4 реальными скриншотами:

```bash
python scripts/generate_image.py --format horizontal --title "ЧТО ПОСМОТРЕТЬ?" --subtitle "Интервью с трейдерами" --screenshots "references/screenshots/ep1.png,references/screenshots/ep2.png,references/screenshots/ep3.png,references/screenshots/ep4.png" --output output/interviews.png
```

## Примеры запросов

См. `examples/sample-requests.md`.

## Структура

- `SKILL.md` - инструкция для агентов Codex, OpenClaw и Hermes.
- `style/` - визуальная система, safe zones, форматы, негативные правила.
- `prompts/` - шаблоны промптов под разные форматы.
- `references/` - пользовательские фото, скриншоты и фоновые референсы.
- `scripts/` - сборка промпта, валидация входов и вызов OpenAI API.
- `output/` - результаты генерации.

## Важно

`telegram-card` в визуальном стандарте целится в 1200x630 downstream. Для `gpt-image-2` скрипт генерирует 1200x640, потому что актуальный Image API требует размеры, кратные 16, затем результат можно кадрировать до 1200x630.
