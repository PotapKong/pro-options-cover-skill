# Prompt Rules

## Базовая структура промпта

1. Указать формат и размер.
2. Описать реальный трейдерский фон.
3. Указать крупный заголовок и короткий подзаголовок.
4. Указать типографику: bold condensed sans-serif, high contrast, thumbnail readable.
5. Указать палитру: dark background, deep exchange green accents, off-white text.
6. Указать бренд-плашку «ПРО ОПЦИОНЫ» маленькой.
7. Добавить negative constraints из `negative-rules.md`.
8. Добавить safe-zone constraints из `safe-zones.md`.

## Текст

- Использовать ровно тот заголовок, который дал пользователь.
- Не придумывать длинные описания.
- Не добавлять списки, дисклеймеры, даты, цены или биржевые обещания.
- Если текст на русском, сохранить русский текст.
- Если модель плохо справляется с мелким текстом, упрощать количество текстовых элементов, а не уменьшать шрифт.

## Фотореализм

Просить:

- realistic trading media cover;
- cinematic but believable lighting;
- sharp professional editorial composition;
- real terminal/monitor atmosphere;
- no synthetic 3D render.

## Работа с image inputs

Если есть фото Сэма:

- explicitly instruct to preserve identity and facial proportions;
- use the reference person as the same person;
- change only lighting, clothing, background, crop, and cover composition.

Если есть скриншоты:

- use the screenshots as actual cards/previews;
- do not alter faces or rewrite embedded screenshot text;
- add only external frame, subtle dim overlay, play icon, and optional short labels.

## Финальный prompt должен быть конкретным

Плохо:

> Сделай стильную обложку про опционы.

Хорошо:

> Vertical 9:16 premium trading media cover, dark realistic workstation with monitors showing candlestick charts, large readable Russian title in bold condensed sans-serif, word "РИСК" in deep exchange green #00B86B, off-white text #F4F6F7, small outlined brand plate "ПРО ОПЦИОНЫ" near top, no small descriptions, no crypto-casino style, no fake logos.
