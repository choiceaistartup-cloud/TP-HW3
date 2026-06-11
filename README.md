# TP HW3 — Docker & Bash

Проект включает в себя два Docker контейнеров:
1. **generator** — Python-скрипт, генерирующий CSV-файл с данными о книгах.
2. **reporter** — Node.js-скрипт, читающий CSV и формирующий HTML-отчёт.
Данные хранятся на хосте в директории `data/`, которая входит внутрь контейнеров.

## Структура проекта

```
├── generator/
│   ├── Dockerfile
│   └── generate.py
├── reporter/
│   ├── Dockerfile
│   ├── report.js
│   └── package.json
├── data/
├── .gitignore
├── generate.py
├── run.sh
└── README.md
```

## Команды

```bash
./run.sh build_generator
./run.sh run_generator
./run.sh create_local_data
./run.sh build_reporter
./run.sh run_reporter
./run.sh structure
./run.sh clear_data
./run.sh inside_generator
./run.sh inside_reporter
./run.sh report_server
```

## Как открыть отчёт в браузере

1. Шаги по порядку:
   ```bash
   ./run.sh build_generator
   ./run.sh run_generator
   ./run.sh build_reporter
   ./run.sh run_reporter
   ./run.sh report_server
   ```
2. Команда `report_server` запускает контейнер на базе `nginx:alpine`, который раздаёт содержимое директории `data/` на порту 8080.
3. Внутри контейнера nginx слушает порт 80. Флаг `-p 8080:80` пробрасывает порт 80 контейнера на порт 8080 хоста Codespaces.
4. GitHub Codespaces автоматически обнаруживает открытые порты. Во вкладке **Ports** появится порт 8080, нужно нажать на значок глобуса.
5. Если порт не появился автоматически, то вкладка **Ports** - **Add Port** - `8080`.
6. URL будет вида: `https://<codespace-name>-8080.app.github.dev/report.html`

### Цепочка проброса портов

```
nginx (контейнер, порт 80)
        |  -p 8080:80
хост Codespaces (порт 8080)
        |  автоматический проброс GitHub
браузер (https://<codespace>-8080.app.github.dev)
```
Запрос из браузера проходит три уровня: браузер - хост Codespaces - контейнер nginx, который отдаёт `report.html` из смонтированной директории `data/`.
