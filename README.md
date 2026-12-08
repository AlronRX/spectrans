<h1 align="center">СПЕЦТРАНС</h1>

<p align="center">
  <strong>Аренда спецтехники в Якутии</strong><br>
  Корпоративный сайт ООО «СПЕЦТРАНС» с каталогом техники и приёмом заявок
</p>

<p align="center">
  <img alt="Python 3.14" src="https://img.shields.io/badge/Python-3.14-ffc629?style=flat-square&logo=python&logoColor=ffc629&labelColor=202428">
  <img alt="Django 5.2" src="https://img.shields.io/badge/Django-5.2-ffc629?style=flat-square&logo=django&logoColor=ffffff&labelColor=202428">
  <img alt="JavaScript" src="https://img.shields.io/badge/JavaScript-Web-ffc629?style=flat-square&logo=javascript&logoColor=ffc629&labelColor=202428">
  <img alt="SQLite и PostgreSQL" src="https://img.shields.io/badge/Database-SQLite_%2F_PostgreSQL-ffc629?style=flat-square&logo=postgresql&logoColor=ffffff&labelColor=202428">
</p>

<p align="center">
  <a href="#возможности">Возможности</a> ·
  <a href="#быстрый-запуск">Быстрый запуск</a> ·
  <a href="#структура-проекта">Структура</a> ·
  <a href="#размещение-на-хостинге">Хостинг</a>
</p>

<p align="center">
  <img src="docs/homepage-preview.png" alt="Главная «Спецтранса»: описание аренды и фотография самосвала SHACMAN" width="1000">
  <br><sub>Предпросмотр обновлённой главной в локальной версии</sub>
</p>

## Возможности

**Для заказчиков.** Посмотреть технику, найти услугу для своего объекта и отправить заявку. В контактах есть телефоны, адрес и карта 2ГИС с переходом к маршруту.

**Для сотрудников.** Добавлять технику и фотографии, управлять услугами и обрабатывать обращения через административную панель Django.

| Раздел | Адрес | Что внутри |
| --- | --- | --- |
| Главная | `/` | Слайд-шоу, информация о компании и контакты |
| Каталог | `/equipment/` | Активные позиции с фото и характеристиками |
| Услуги | `/services/` | Земляные работы, перевозки и расчистка |
| Выполненные работы | `/portfolio/` | Проекты и объекты компании |
| Заявка | `/order/` | Форма обращения с контактами и описанием задачи |
| Админка | `/admin/` | Каталог, услуги и работа с заявками |

### Как проходит заявка

```mermaid
flowchart LR
    visitor["Заказчик"] --> form["Форма заявки"]
    form --> db[("База данных")]
    db --> admin["Админка Django"]
    form -. "При настроенном SMTP" .-> mail["Почта компании"]
```

## Быстрый запуск

Понадобятся **Git** и **Python 3.14**. Если репозиторий уже скачан, откройте папку с `manage.py` и пропустите клонирование.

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

<details>
<summary><strong>Команды для Linux и macOS</strong></summary>

```bash
git clone https://github.com/AlronRX/spectrans.git
cd spectrans
python3.14 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
test -f .env || cp .env.example .env
.venv/bin/python manage.py migrate
.venv/bin/python manage.py runserver
```

</details>

Откройте [локальную главную](http://127.0.0.1:8000/). Остановить сервер можно через **Ctrl+C**.

<details>
<summary><strong>Первый вход в админку и наполнение каталога</strong></summary>

Создайте администратора:

```powershell
.\.venv\Scripts\python.exe manage.py createsuperuser
```

На Linux и macOS используйте `.venv/bin/python manage.py createsuperuser`.

Откройте [админку](http://127.0.0.1:8000/admin/) и добавьте позиции в раздел «Каталог спецтехники». После первых миграций каталог будет пуст: позиции и их фотографии добавляются через админку.

</details>

## Структура проекта

```text
spectrans/
├── config/       Настройки Django и общие маршруты
├── core/         Главная, компания и контакты
├── equipment/    Модели и каталог спецтехники
├── services/     Данные об услугах
├── orders/       Форма заявки и работа с обращениями
├── portfolio/    Выполненные работы
├── templates/    HTML-шаблоны
├── static/       CSS, JavaScript и изображения
├── docs/         Материалы для документации
└── manage.py     Команды управления Django
```

## Размещение на хостинге

Для установки зависимостей используйте [`requirements.txt`](requirements.txt), а для настроек окружения — [`.env.example`](.env.example). Инструкция по Django, PostgreSQL, HTTPS и сборке статики находится в [`config/README.md`](config/README.md).

<details>
<summary><strong>Как внести изменения через Pull Request</strong></summary>

```bash
git switch main
git pull --ff-only origin main
git switch -c feature/short-description
```

После коммита отправьте ветку командой `git push -u origin HEAD` и откройте Pull Request в `main`.

</details>

---

Проект разрабатывается в рамках учебной практики. Источники и лицензии изображений собраны отдельно для [техники](static/images/equipment/ATTRIBUTION.txt) и [услуг](static/images/services/ATTRIBUTION.txt).
