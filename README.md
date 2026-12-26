# 🎲 Steam Randomizer 100%

Небольшая утилита на Python для охотников за достижениями в Steam. Помогает выбрать случайную игру из библиотеки, в которой ещё не выбиты все достижения, а также показывает список игр, уже пройденных на 100%. Которую написала неросеть Gemini.

## ✨ Возможности
* **Умный рандом:** выбирает случайную игру из библиотеки, автоматически пропуская игры без достижений и игры, уже завершённые на 100%.
* **Баннеры игр:** подгружает обложку выбранной игры напрямую из Steam.
* **Список 100% игр:** сканирует библиотеку и выводит все полностью пройденные игры.
* **Две темы оформления:** современный тёмный стиль Steam и классический оливковый интерфейс Steam 2003 (в стиле Half-Life 1 / CS 1.6).

<img width="456" height="549" alt="modern" src="https://github.com/user-attachments/assets/dfc78347-0e81-4fe7-9749-389af76bc27e" /> <img width="457" height="550" alt="modern1" src="https://github.com/user-attachments/assets/fb50dd69-9ded-4b9b-b1cf-fe717c29b4d9" /> <img width="423" height="437" alt="modern2" src="https://github.com/user-attachments/assets/7e0935a3-2422-4c94-9af7-5c5fb7560d36" />

<img width="448" height="550" alt="classic" src="https://github.com/user-attachments/assets/db98ab76-8a5d-423d-be04-bc84840cabd7" /> <img width="457" height="549" alt="classic1" src="https://github.com/user-attachments/assets/360cf798-28b7-4c25-8743-e2a4f8d217e4" /> <img width="423" height="439" alt="classic2" src="https://github.com/user-attachments/assets/ee387f2a-59ff-4b3f-bad1-a43610012fd7" />


* **Простой ввод:** достаточно ввести `SteamID64`, короткий ID или обычную ссылку на профиль.

## 🚀 Запуск из исходного кода
1. Установите Python 3.10+ и библиотеку для работы с изображениями:
   ```bash
   pip install -r requirements.txt
   ```
2. Получите бесплатный ключ на странице [Steam Web API Key](https://steamcommunity.com) и впишите его в переменную `BUILTIN_API_KEY` в начале файла `steam_randomizer.py`.
3. Запустите программу:
   ```bash
   python steam_randomizer.py
   ```

## 📦 Сборка в `.exe`
```bash
python -m PyInstaller --onefile --noconsole --icon=icon.ico --add-data "icon.ico;." steam_randomizer.py
```

> **Примечание:** Для работы программы в настройках приватности вашего профиля Steam пункты *«Мой профиль»* и *«Доступ к игровой информации»* должны быть установлены в положение **«Открытый»**.


# 🎲 Steam Randomizer 100%

A small Python utility for Steam achievement hunters. It helps you select a random game from your library that doesn't yet have all its achievements unlocked, and also displays a list of games you’ve already completed 100%. Written by the Gemini AI.

## ✨ Features
* **Smart Randomizer:** Selects a random game from your library, automatically skipping titles that lack achievements or have already been 100% completed.
* **Game Banners:** Fetches the cover art for the selected game directly from Steam.
* **100% Completed Games List:** Scans your library and displays all games you have fully completed.
* **Two Visual Themes:** Choose between the modern dark Steam style or the classic olive-green interface from Steam 2003 (reminiscent of *Half-Life 1* / *CS 1.6*).
* <img width="456" height="549" alt="modern" src="https://github.com/user-attachments/assets/dfc78347-0e81-4fe7-9749-389af76bc27e" /> <img width="457" height="550" alt="modern1" src="https://github.com/user-attachments/assets/fb50dd69-9ded-4b9b-b1cf-fe717c29b4d9" /> <img width="423" height="437" alt="modern2" src="https://github.com/user-attachments/assets/7e0935a3-2422-4c94-9af7-5c5fb7560d36" />

<img width="448" height="550" alt="classic" src="https://github.com/user-attachments/assets/db98ab76-8a5d-423d-be04-bc84840cabd7" /> <img width="457" height="549" alt="classic1" src="https://github.com/user-attachments/assets/360cf798-28b7-4c25-8743-e2a4f8d217e4" /> <img width="423" height="439" alt="classic2" src="https://github.com/user-attachments/assets/ee387f2a-59ff-4b3f-bad1-a43610012fd7" />


* **Simple Input:** Just enter your `SteamID64`, short ID, or a standard link to your Steam profile.

## 🚀 Running from Source Code
1. Install Python 3.10+ and the required image-processing library:
   ```bash
   pip install -r requirements.txt
   ```
2. Obtain a free key from the [Steam Web API Key](https://steamcommunity.com) page and enter it into the `BUILTIN_API_KEY` variable at the beginning of the `steam_randomizer.py` file.
3. Run the program:
   ```bash
   python steam_randomizer.py
   ```

## 📦 Building into an `.exe`
```bash
python -m PyInstaller --onefile --noconsole --icon=icon.ico --add-data "icon.ico;." steam_randomizer.py
```

> **Note:** For the program to work, the *“My Profile”* and *“Game Details”* settings in your Steam profile privacy settings must be set to **“Public”**.
