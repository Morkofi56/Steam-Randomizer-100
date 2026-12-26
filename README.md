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
| ![Современная тема]( <img width="450" height="596" alt="image" src="https://github.com/user-attachments/assets/c75a7989-b254-4ce5-a441-c9c381f75441" /> ) 
| Тёмно-синяя палитра современного клиента Steam (`#1b2838`), голубые акценты (`#66c0f4`) и плоские кнопки. |
|![Классическая тема]( <img width="447" height="604" alt="image" src="https://github.com/user-attachments/assets/2fa9f12b-53f6-48a3-a920-d3f9572b27b5" /> ) |
| Оливково-зелёный интерфейс VGUI (`#4c5844`), рельефные рамки, шрифт `Tahoma` и золотистые заголовки (`#c4b550`). |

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

A desktop utility written in Python, designed for Steam achievement hunters. The program randomly selects a game from your library that still has unearned achievements, displays its cover art, and lets you view a complete list of games you have already completed 100%.
---

## ✨ Features
* **Smart Randomizer:** Selects a random game from your library, automatically excluding titles that lack achievements or have already been 100% completed.
* **Game Banners:** Fetches the official cover art for the selected game directly from the Steam database.
* **100% Completed Games List:** Scans your library and opens a separate window displaying all games you have fully completed, along with an achievement counter.
* **Security:** Your API key and SteamID are entered within the application, masked by asterisks (with an option to reveal them by clicking the `👁` icon), and stored locally in a file named `steam_randomizer_config.json`.
* **Flexible Profile Input:** Supports 17-digit `SteamID64` values, short IDs, or full profile URLs.
* ---

## 🎨 Interface and Themes
In the top-right corner of the program, there is a button that allows you to instantly switch between two visual styles (your chosen theme is saved even after restarting the application):

| Modern Steam | Classic Steam 2003 (CS 1.6 / HL1) |
| :---: | :---: |
| ![Modern Theme]( <img width="450" height="596" alt="image" src="https://github.com/user-attachments/assets/c75a7989-b254-4ce5-a441-c9c381f75441" /> ) 
| Features the dark blue color palette of the modern Steam client (`#1b2838`), light blue accents (`#66c0f4`), and flat-style buttons. |
| ![Classic Theme]( <img width="447" height="604" alt="image" src="https://github.com/user-attachments/assets/2fa9f12b-53f6-48a3-a920-d3f9572b27b5" /> ) |
 | Features the olive-green VGUI interface (`#4c5844`), beveled borders, the `Tahoma` font, and gold-colored headers (`#c4b550`). |

---
--

## 🔑 How to Get a Steam Web API Key (Guide)
The program requires a free, personal **Steam Web API Key** (this is used solely to read your list of games and achievements; it is never shared or transmitted elsewhere):

1. Log in to your account via your browser at [https://steamcommunity.com](https://steamcommunity.com) *(or click the **"Where can I get a key?"** button directly within the program window)*.
2. In the **"Domain Name"** field, enter any word using Latin characters—for example: `randomizer` or `localhost`.
3. Check the box to agree to the Steam Web API Terms of Use, then click **"Register"**.
4. Copy the 32-character code that appears in the **"Key"** field and paste it into the first input field in the program.

**Important:** For the program to be able to read your library, the **"My profile"** and **"Game details"** settings in your Steam profile privacy settings must both be set to **"Public"**.

---

🚀Installation and Execution

### Option 1. Ready-to-use `.exe` (Windows)
1. Go to the **[Releases](../../releases)** section on the right side of the repository page.
2. Download the latest `steam_randomizer.exe` file and run it.

### Option 2. Running from source code (Python 3.10+)
1. Download the repository or the `steam_randomizer.py` file.
2. Install the image processing library:
   ```bash
   pip install Pillow
   ```
3. Run the program:
   ```bash
   python steam_randomizer.py
   ```

   ## 📦 Building the `.exe` yourself
If you would like to build the executable file yourself (place an `icon.ico` file in the same folder as the script):
```bash
python -m PyInstaller --onefile --noconsole --icon=icon.ico --add-data "icon.ico;." steam_randomizer.py
```
