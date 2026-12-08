<p align="center">
  <img src="static/images/brand/logo-v1.png" alt="Логотип СПЕЦТРАНС" width="270">
</p>

<h1 align="center">СПЕЦТРАНС</h1>

<p align="center">
  Корпоративный сайт компании по аренде спецтехники в Якутии
</p>

<p align="center">
  <a href="#возможности">Возможности</a> ·
  <a href="#локальный-запуск">Локальный запуск</a> ·
  <a href="#структура-проекта">Структура проекта</a> ·
  <a href="#размещение-на-хостинге">Хостинг</a>
</p>

<p align="center">
  <img src="static/images/equipment/shacman-x3000.webp" alt="Самосвал SHACMAN X3000 из каталога спецтехники" width="780">
</p>

## О проекте

Сайт знакомит заказчика с автопарком и услугами ООО «СПЕЦТРАНС». Посетитель может посмотреть технику, узнать, какие работы выполняет компания, и оставить заявку на аренду. Сотрудники работают с каталогом и заявками в административной панели Django.

Проект разрабатывается в рамках учебной практики.

## Возможности

| Раздел | Что в нём |
| --- | --- |
| Главная | Автослайдер с фотографиями техники, кратко о компании, услуги и контакты |
| Каталог | Активные позиции из базы данных с фотографиями и характеристиками |
| Услуги | Земляные и погрузочные работы, перевозка техники и материалов, расчистка территории |
| Выполненные работы | Объекты и проекты компании |
| Заявка | Сохранение обращения в базе и уведомление по почте при настроенном SMTP |
| Контакты | Телефоны, почта, адрес и карта 2ГИС |
| Админка | Управление техникой, услугами и заявками |

**Стек:** Python 3.14 · Django 5.2 · HTML · CSS · JavaScript · SQLite / PostgreSQL

## Локальный запуск

Нужны **Git** и **Python 3.14**. Для разработки используется SQLite. Откройте в VS Code папку, где лежат `manage.py` и `requirements.txt`.

### Windows · PowerShell

```powershell
git clone https://github.com/AlronRX/spectrans.git
cd spectrans
py -3.14 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
if (!(Test-Path .env)) { Copy-Item .env.example .env }
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py runserver
```

Если репозиторий уже скачан, перейдите в его корневую папку и начните с создания виртуального окружения.

### Linux / macOS

```bash
git clone https://github.com/AlronRX/spectrans.git
cd spectrans
python3.14 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
test -f .env || cp .env.example .env
.venv/bin/python manage.py migrate
.venv/bin/python manage.py runserver
```

Откройте [главную](http://127.0.0.1:8000/) или [панель администратора](http://127.0.0.1:8000/admin/). Для первого входа в админку создайте пользователя:

```powershell
.\.venv\Scripts\python.exe manage.py createsuperuser
```

В Linux и macOS используйте `.venv/bin/python manage.py createsuperuser`. Свежая база создаётся с пустым каталогом. Позиции техники добавляются через админку.

## Структура проекта

```text
spectrans/
├── config/       # Настройки Django и общие маршруты
├── core/         # Главная, компания и контакты
├── equipment/    # Каталог и модели техники
├── services/     # Данные об услугах
├── orders/       # Форма заявок и обработка обращений
├── portfolio/    # Выполненные работы
├── templates/    # HTML-шаблоны Django
├── static/       # Стили, JavaScript и изображения
└── manage.py     # Команды управления Django
```

## Работа с Git

Перед началом работы обновите `main` и создайте ветку под задачу:

```bash
git switch main
git pull --ff-only origin main
git switch -c feature/short-description
```

После коммита отправьте ветку командой `git push -u origin HEAD` и откройте Pull Request в `main`.

## Размещение на хостинге

Для хостинга настройте переменные окружения, PostgreSQL и HTTPS. Шаблон переменных находится в [`.env.example`](.env.example). Порядок запуска, миграций и сборки статики описан в [инструкции по размещению](config/README.md).

Источники и лицензии фотографий указаны в файлах для [техники](static/images/equipment/ATTRIBUTION.txt) и [услуг](static/images/services/ATTRIBUTION.txt).
