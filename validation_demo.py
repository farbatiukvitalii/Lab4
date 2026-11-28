# Лабораторна робота №4 — Регулярні вирази (Python, модуль re)

Потрібен лише Python 3.10+ (сторонні пакети не потрібні).

## Запуск (термінал у папці Lab4_Regex)

    python analyze_logs.py                      # data/app.log (18 базових + 3 власні рядки)
    python analyze_logs.py data/app_original.log  # лише 18 оригінальних рядків
    python validation_demo.py

На Linux/macOS замість `python` використовуйте `python3`.

## Файли
- `data/app.log` — оригінальні 18 рядків + 2 власні коректні + 1 навмисно некоректний (рядки 19–21)
- `data/app_original.log` — оригінальний журнал із методички без змін
- `patterns.txt` — проміжні шаблони
- `analyze_logs.py` — аналіз журналу (з власною модифікацією, розділ 13)
- `validation_demo.py` — fullmatch-валідація та re.sub()

## Власна модифікація (розділ 13)
1. Counter за HTTP status-кодами.
2. Список записів зі status >= 400.
3. Унікальні path з числовим ID (`/api/[A-Za-z_-]+/\d+`).
4. У app.log додано 2 коректні рядки (19, 20) і 1 некоректний (21).
5. Рядок 21 потрапляє до invalid_lines, бо method=PATCH не входить до `GET|POST|PUT|DELETE`
   у LOG_PATTERN, тож fullmatch() повертає None.
