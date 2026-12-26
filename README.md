# 🎲 Steam Randomizer 100%

Десктопная утилита на Python для охотников за достижениями в Steam. Программа случайным образом выбирает игру из вашей библиотеки, в которой ещё остались невыбитые достижения, загружает её обложку и позволяет посмотреть полный список игр, уже пройденных на 100%.

---

## ✨ Возможности
* **Умный рандом:** выбирает случайную игру из вашей библиотеки, автоматически исключая игры без достижений и игры, уже завершённые на 100%.
* **Баннеры игр:** подгружает официальную обложку выбранной игры напрямую из базы Steam.
* **Список 100% игр:** сканирует библиотеку и открывает отдельное окно со всеми полностью пройденными играми и счётчиком достижений.
* **Безопасность:** API-ключ и SteamID вводятся в окне программы, скрываются звёздочками (с возможностью просмотра по кнопке `👁`) и сохраняются локально в `steam_randomizer_config.json`.
* **Универсальный ввод профиля:** поддерживает 17-значный `SteamID64`, короткий ID или полную ссылку на профиль.

---

## 🎨 Интерфейс и темы оформления
В правом верхнем углу программы доступна кнопка мгновенного переключения между двумя стилями оформления (выбранная тема сохраняется при перезапуске):


| Современный Steam | Классический Steam 2003 (CS 1.6 / HL1) |
| :---: | :---: |
| ![Современная тема](modern.png) | ![Классическая тема](classic.png) |


---

## 🔑 Как получить Steam Web API Key (Гайд)
Для работы программы требуется бесплатный личный ключ **Steam Web API Key** (он используется только для чтения списка ваших игр и достижений и никуда не передаётся):

1. Авторизуйтесь в браузере на странице регистрации ключа: [https://steamcommunity.com](https://steamcommunity.com) *(или нажмите кнопку **«Где взять ключ?»** прямо в окне программы)*.
2. В поле **«Имя домена» (Domain Name)** введите любое слово на латинице, например: `randomizer` или `localhost`.
3. Поставьте галочку согласия с условиями использования Steam Web API и нажмите **«Зарегистрировать» (Register)**.
4. Скопируйте появившийся 32-значный код из строки **«Ключ» (Key)** и вставьте его в первое поле программы.

> **Важно:** Чтобы программа смогла прочитать вашу библиотеку, в настройках приватности профиля Steam пункты **«Мой профиль»** и **«Доступ к игровой информации»** должны быть установлены в положение **«Открытый»**.

---

## 🚀 Установка и запуск

### Вариант 1. Готовый `.exe` (Windows)
1. Перейдите в раздел **[Releases](../../releases)** справа на странице репозитория.
2. Скачайте последний файл `steam_randomizer.exe` и запустите его.

### Вариант 2. Запуск из исходного кода (Python 3.10+)
1. Скачайте репозиторий или файл `steam_randomizer.py`.
2. Установите библиотеку для обработки изображений:
   ```bash
   pip install Pillow
   ```
3. Запустите программу:
   ```bash
   python steam_randomizer.py
   ```

---

## 📦 Самостоятельная сборка в `.exe`
Если вы хотите собрать исполняемый файл самостоятельно (поместите файл иконки `icon.ico` в папку со скриптом):
```bash
python -m PyInstaller --onefile --noconsole --icon=icon.ico --add-data "icon.ico;." steam_randomizer.py
```
# 🎲 Steam Randomizer 100%

A lightweight desktop utility built with Python for Steam achievement hunters. It randomly picks a game from your library that still has uncompleted achievements, fetches its official store banner, and lets you view a full list of your 100% completed games.

---

## ✨ Features
* **Smart Randomizer:** Picks a random game from your library while automatically skipping games without achievements and games already completed to 100%.
* **Game Banners:** Fetches the official header artwork directly from Steam.
* **100% Completed List:** Scans your library and displays all perfected games with achievement counts in a separate window.
* **Bilingual UI (EN / RU):** Instant language switching right in the top bar (`🌐 EN / RU`).
* **Privacy & Safety:** Your API key and SteamID are entered directly in the UI, masked with asterisks (`👁` toggle available), and stored locally in `steam_randomizer_config.json`.
* **Flexible Profile Input:** Supports 17-digit `SteamID64`, custom vanity IDs, or full Steam profile URLs.

---

## 🎨 Interface & Themes
Switch between two built-in themes anytime using the button in the top-right corner (your preference is saved automatically):

| Modern Steam | Classic Steam 2003 (CS 1.6 / HL1) |
| :---: | :---: |
| ![Modern Theme](modernENG.png) | ![Classic Theme](classicENG.png) |
| Dark blue palette of the modern Steam client (`#1b2838`), light blue accents (`#66c0f4`), and flat buttons. | Olive-green VGUI interface (`#4c5844`), raised 3D borders, `Tahoma` font, and gold headers (`#c4b550`). |

---

## 🔑 How to Get a Steam Web API Key
To fetch your library and achievement progress, the app requires a free personal **Steam Web API Key** (used strictly for read-only requests and never shared):

1. Sign in with your Steam account on the official API registration page: [https://steamcommunity.com](https://steamcommunity.com) *(or click **Get API Key** directly inside the app)*.
2. Enter any domain name in Latin characters (e.g., `randomizer` or `localhost`).
3. Agree to the Steam Web API Terms of Use and click **Register**.
4. Copy the 32-character **Key** and paste it into the first input field in the app.

> **Important:** Make sure your Steam profile and **Game details** are set to **Public** in your Steam Privacy Settings so the app can read your library.

---

## 🚀 Installation & Usage

### Option 1. Ready-to-use `.exe` (Windows)
1. Go to the **[Releases](../../releases)** section on the right side of the repository page.
2. Download the latest `steam_randomizer.exe` and run it.

### Option 2. Run from Source (Python 3.10+)
1. Clone the repository or download `steam_randomizer.py`.
2. Install the required image processing library:
   ```bash
   pip install Pillow
   ```
3. Run the application:
   ```bash
   python steam_randomizer.py
   ```

---

## 📦 Building `.exe` Yourself
If you want to compile the executable yourself (make sure `icon.ico` is placed in the same directory as the script):
```bash
python -m PyInstaller --onefile --noconsole --icon=icon.ico --add-data "icon.ico;." steam_randomizer.py
```
