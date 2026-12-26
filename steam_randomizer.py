import tkinter as tk
from tkinter import messagebox
import urllib.request, urllib.parse, urllib.error
import random, threading, json, io, os, sys, re, webbrowser
from PIL import Image, ImageTk

CONFIG_FILE = "steam_randomizer_config.json"
cached_games, last_steam_id, current_banner_img = [], "", None

LANGS = {
    "ru": {
        "lang_btn": "🌐 EN",
        "theme_to_classic": "🎨 Тема: Steam 2003",
        "theme_to_modern": "🎨 Тема: Современный",
        "api_label": "Steam Web API Key:",
        "api_help": "Где взять ключ?",
        "profile_label": "SteamID64 или ссылка на профиль:",
        "status_ready": "Введите API-ключ, профиль и выберите действие",
        "banner_placeholder": "[ Здесь появится обложка игры ]",
        "banner_na": "[ Обложка недоступна ]",
        "btn_roll": "🎲 СЛУЧАЙНАЯ ИГРА",
        "btn_comp": "🏆 ИГРЫ НА 100%",
        "status_loading": "Определяю профиль и загружаю библиотеку...",
        "status_scan_100": "Загружаю библиотеку для поиска 100% игр...",
        "status_checking": "Проверяю ({total} игр): {name}...",
        "status_banner": "Загружаю баннер: {name}...",
        "status_found": "ПОДХОДЯЩАЯ ИГРА НАЙДЕНА:",
        "ach_text": "Достижения: {u} из {t} ({p}%)",
        "status_done": "Поиск завершен",
        "no_games": "Подходящих игр не найдено!",
        "err_title": "Ошибка",
        "warn_title": "Внимание",
        "warn_api": "Введите ваш Steam Web API Key.\nПолучить его можно по ссылке «Где взять ключ?».",
        "warn_prof": "Введите SteamID64, короткий ID или ссылку на профиль Steam.",
        "err_403": "Ошибка доступа (403). Проверьте правильность Steam Web API Key.",
        "err_429": "Слишком много запросов (429). Подождите пару минут.",
        "err_http": "Ошибка сервера Steam: HTTP {code}",
        "err_prof": "Профиль «{prof}» не найден.",
        "err_empty": "Список игр пуст. Откройте «Доступ к игровой информации» в настройках приватности Steam.",
        "scan_progress": "Сканирую [{i}/{total}]: {name}...",
        "scan_done": "Готово! Найдено игр на 100%: {count}",
        "win_100_title": "Пройдено на 100% ({count})",
        "win_100_hdr": "🏆 ИГРЫ НА 100% — ВСЕГО: {count}",
        "win_100_empty": " Игр, пройденных на 100%, пока не найдено."
    },
    "en": {
        "lang_btn": "🌐 RU",
        "theme_to_classic": "🎨 Theme: Steam 2003",
        "theme_to_modern": "🎨 Theme: Modern Steam",
        "api_label": "Steam Web API Key:",
        "api_help": "Get API Key",
        "profile_label": "SteamID64 or Profile URL:",
        "status_ready": "Enter API key, profile and choose an action",
        "banner_placeholder": "[ Game banner will appear here ]",
        "banner_na": "[ Banner unavailable ]",
        "btn_roll": "🎲 RANDOM GAME",
        "btn_comp": "🏆 100% GAMES",
        "status_loading": "Resolving profile and loading library...",
        "status_scan_100": "Loading library to scan 100% games...",
        "status_checking": "Checking ({total} games): {name}...",
        "status_banner": "Loading banner: {name}...",
        "status_found": "MATCHING GAME FOUND:",
        "ach_text": "Achievements: {u} of {t} ({p}%)",
        "status_done": "Search completed",
        "no_games": "No matching games found!",
        "err_title": "Error",
        "warn_title": "Warning",
        "warn_api": "Please enter your Steam Web API Key.\nClick 'Get API Key' to obtain one.",
        "warn_prof": "Please enter SteamID64, custom ID, or profile URL.",
        "err_403": "Access denied (403). Please verify your Steam Web API Key.",
        "err_429": "Too many requests (429). Please wait a couple of minutes.",
        "err_http": "Steam server error: HTTP {code}",
        "err_prof": "Steam profile '{prof}' not found.",
        "err_empty": "Game list is empty. Set 'Game details' to Public in Steam privacy settings.",
        "scan_progress": "Scanning [{i}/{total}]: {name}...",
        "scan_done": "Done! 100% completed games found: {count}",
        "win_100_title": "100% Completed ({count})",
        "win_100_hdr": "🏆 100% COMPLETED GAMES — TOTAL: {count}",
        "win_100_empty": " No 100% completed games found yet."
    }
}

THEMES = {
    "modern": {
        "bg": "#1b2838", "panel": "#171a21", "card": "#2a475e",
        "fg": "#c7d5e0", "title": "#ffffff", "accent": "#66c0f4", "status": "#8f98a0",
        "entry_bg": "#2a3f5a", "entry_fg": "#ffffff",
        "btn_bg": "#5c7e10", "btn_fg": "#ffffff", "btn_act": "#75b022",
        "sec_bg": "#2a475e", "sec_fg": "#66c0f4", "font": "Segoe UI", "rel": "flat", "bd": 0
    },
    "classic": {
        "bg": "#4c5844", "panel": "#3e4637", "card": "#3e4637",
        "fg": "#d8ded3", "title": "#c4b550", "accent": "#c4b550", "status": "#a0aa95",
        "entry_bg": "#3e4637", "entry_fg": "#d8ded3",
        "btn_bg": "#4c5844", "btn_fg": "#d8ded3", "btn_act": "#5a6850",
        "sec_bg": "#4c5844", "sec_fg": "#c4b550", "font": "Tahoma", "rel": "raised", "bd": 2
    }
}

def tr(key, **kwargs):
    text = LANGS.get(current_lang, LANGS["ru"]).get(key, key)
    return text.format(**kwargs) if kwargs else text

def load_config():
    if os.path.exists(CONFIG_FILE):
        try:
            with open(CONFIG_FILE, "r", encoding="utf-8") as f:
                d = json.load(f)
                if d.get("theme") not in THEMES:
                    d["theme"] = "modern"
                if d.get("lang") not in LANGS:
                    d["lang"] = "ru"
                return d
        except Exception:
            pass
    return {"api_key": "", "profile": "", "theme": "modern", "lang": "ru"}

def save_config(api_key, profile, theme, lang):
    try:
        with open(CONFIG_FILE, "w", encoding="utf-8") as f:
            json.dump({"api_key": api_key, "profile": profile, "theme": theme, "lang": lang}, f)
    except Exception:
        pass

def api_get(api_key, iface, method, ver, params):
    params.update({"key": api_key, "format": "json"})
    host = "https://" + "api." + "steampowered.com"
    url = f"{host}/{iface}/{method}/{ver}/?{urllib.parse.urlencode(params)}"
    req = urllib.request.Request(url, headers={"User-Agent": "SteamRandomizer/3.1"})
    try:
        with urllib.request.urlopen(req, timeout=15) as r:
            return json.loads(r.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        if e.code == 403:
            raise ValueError(tr("err_403"))
        if e.code == 429:
            raise ValueError(tr("err_429"))
        raise ValueError(tr("err_http", code=e.code))

def fetch_banner(appid):
    urls = []
    try:
        store_host = "https://" + "store." + "steampowered.com"
        api_url = f"{store_host}/api/appdetails?appids={appid}"
        req = urllib.request.Request(api_url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=8) as r:
            info = json.loads(r.read().decode("utf-8"))
        app_data = info.get(str(appid), {})
        if app_data.get("success") and "data" in app_data:
            header_url = app_data["data"].get("header_image")
            if header_url:
                urls.append(header_url)
    except Exception:
        pass

    cdn1 = "https://" + "shared.akamai." + "steamstatic.com"
    cdn2 = "https://" + "cdn.akamai." + "steamstatic.com"
    urls.extend([
        f"{cdn1}/store_item_assets/steam/apps/{appid}/header.jpg",
        f"{cdn2}/steam/apps/{appid}/header.jpg",
    ])
    for url in urls:
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=8) as r:
                img = Image.open(io.BytesIO(r.read())).convert("RGB")
            return img.resize((400, 187), Image.Resampling.LANCZOS)
        except Exception:
            continue
    return None

def resolve_steam_id(api_key, user_input):
    user_input = user_input.strip().rstrip("/")
    m_prof = re.search(r"(\d{17})", user_input)
    if m_prof:
        return m_prof.group(1)
    m_id = re.search(r"/id/([^/?#]+)", user_input)
    vanity = m_id.group(1) if m_id else user_input
    resp = api_get(api_key, "ISteamUser", "ResolveVanityURL", "v0001", {"vanityurl": vanity}).get("response", {})
    if resp.get("success") == 1 and "steamid" in resp:
        return resp["steamid"]
    raise ValueError(tr("err_prof", prof=user_input))

def get_owned_games(api_key, steam_id):
    games = api_get(api_key, "IPlayerService", "GetOwnedGames", "v0001", {
        "steamid": steam_id, "include_appinfo": 1, "include_played_free_games": 1
    }).get("response", {}).get("games", [])
    if not games:
        raise ValueError(tr("err_empty"))
    return games

def get_ach_counts(api_key, steam_id, appid):
    try:
        stats = api_get(api_key, "ISteamUserStats", "GetPlayerAchievements", "v0001", {
            "steamid": steam_id, "appid": appid
        }).get("playerstats", {})
    except Exception:
        return None
    if not stats.get("success") or "achievements" not in stats:
        return None
    achs = stats["achievements"]
    total = len(achs)
    if total == 0:
        return None
    unlocked = sum(1 for a in achs if a.get("achieved") == 1)
    return unlocked, total
def set_buttons_state(state):
    btn_roll.config(state=state)
    btn_completed.config(state=state)

def find_random_game(api_key, user_input):
    global cached_games, last_steam_id
    try:
        steam_id = resolve_steam_id(api_key, user_input)
        if not cached_games or steam_id != last_steam_id:
            cached_games = get_owned_games(api_key, steam_id)
            last_steam_id = steam_id

        pool = cached_games.copy()
        random.shuffle(pool)

        for game in pool:
            appid = game["appid"]
            name = game.get("name", f"AppID {appid}")
            root.after(0, lambda n=name: lbl_status.config(text=tr("status_checking", total=len(cached_games), name=n)))

            counts = get_ach_counts(api_key, steam_id, appid)
            if counts is not None and counts[0] < counts[1]:
                unlocked, total = counts
                root.after(0, lambda n=name: lbl_status.config(text=tr("status_banner", name=n)))
                pil_img = fetch_banner(appid)
                def _show(n=name, u=unlocked, t=total, im=pil_img):
                    global current_banner_img
                    lbl_status.config(text=tr("status_found"))
                    lbl_result.config(text=n)
                    lbl_progress.config(text=tr("ach_text", u=u, t=t, p=round(u / t * 100, 1)))
                    if im:
                        current_banner_img = ImageTk.PhotoImage(im)
                        lbl_banner.config(image=current_banner_img, text="", width=400, height=187)
                    else:
                        current_banner_img = None
                        lbl_banner.config(image="", text=tr("banner_na"), width=55, height=11)
                    set_buttons_state(tk.NORMAL)
                root.after(0, _show)
                return

        root.after(0, lambda: (lbl_status.config(text=tr("status_done")), lbl_result.config(text=tr("no_games")), set_buttons_state(tk.NORMAL)))
    except Exception as e:
        err = str(e)
        root.after(0, lambda: (messagebox.showerror(tr("err_title"), err), lbl_status.config(text=tr("err_title")), set_buttons_state(tk.NORMAL)))

def show_completed_window(completed_list):
    t, f = THEMES[current_theme_key], THEMES[current_theme_key]["font"]
    is_cl = (current_theme_key == "classic")
    win = tk.Toplevel(root)
    win.title(tr("win_100_title", count=len(completed_list)))
    win.geometry("430x420")
    win.resizable(False, False)
    win.config(bg=t["bg"])

    hdr = tk.Label(win, text=tr("win_100_hdr", count=len(completed_list)), bg=t["panel"], fg=t["title"], font=(f, 10, "bold"), pady=10)
    hdr.pack(fill="x")

    frame = tk.Frame(win, bg=t["bg"])
    frame.pack(fill="both", expand=True, padx=15, pady=12)

    sb = tk.Scrollbar(frame)
    sb.pack(side="right", fill="y")

    lb = tk.Listbox(
        frame, yscrollcommand=sb.set, bg=t["card"], fg=t["fg"],
        selectbackground=t["btn_bg"], selectforeground=t["title"],
        font=(f, 10), relief="sunken" if is_cl else "flat", bd=2 if is_cl else 0
    )
    if completed_list:
        for idx, (name, total) in enumerate(sorted(completed_list, key=lambda x: x[0].lower()), 1):
            lb.insert(tk.END, f" {idx}. {name}  [{total}/{total}]")
    else:
        lb.insert(tk.END, tr("win_100_empty"))
    lb.pack(side="left", fill="both", expand=True)
    sb.config(command=lb.yview)

def scan_all_completed(api_key, user_input):
    global cached_games, last_steam_id
    try:
        steam_id = resolve_steam_id(api_key, user_input)
        if not cached_games or steam_id != last_steam_id:
            cached_games = get_owned_games(api_key, steam_id)
            last_steam_id = steam_id

        completed = []
        total_games = len(cached_games)
        for i, game in enumerate(cached_games, 1):
            appid = game["appid"]
            name = game.get("name", f"AppID {appid}")
            root.after(0, lambda idx=i, n=name: lbl_status.config(text=tr("scan_progress", i=idx, total=total_games, name=n)))
            counts = get_ach_counts(api_key, steam_id, appid)
            if counts is not None and counts[0] == counts[1]:
                completed.append((name, counts[1]))

        def _done():
            lbl_status.config(text=tr("scan_done", count=len(completed)))
            set_buttons_state(tk.NORMAL)
            show_completed_window(completed)
        root.after(0, _done)
    except Exception as e:
        err = str(e)
        root.after(0, lambda: (messagebox.showerror(tr("err_title"), err), lbl_status.config(text=tr("err_title")), set_buttons_state(tk.NORMAL)))

def validate_and_run(worker_fn, start_msg_key):
    api_key = entry_api.get().strip()
    prof = entry_profile.get().strip()
    if not api_key:
        messagebox.showwarning(tr("warn_title"), tr("warn_api"))
        return
    if not prof:
        messagebox.showwarning(tr("warn_title"), tr("warn_prof"))
        return
    save_config(api_key, prof, current_theme_key, current_lang)
    set_buttons_state(tk.DISABLED)
    lbl_status.config(text=tr(start_msg_key))
    threading.Thread(target=worker_fn, args=(api_key, prof), daemon=True).start()

def start_roll():
    lbl_result.config(text="...")
    lbl_progress.config(text="")
    validate_and_run(find_random_game, "status_loading")

def start_completed_scan():
    validate_and_run(scan_all_completed, "status_scan_100")

def open_api_help(event=None):
    url = "https://" + "steamcommunity.com" + "/dev/apikey"
    webbrowser.open(url)

def toggle_api_visibility():
    if entry_api.cget("show") == "*":
        entry_api.config(show="")
        btn_eye.config(text="🙈")
    else:
        entry_api.config(show="*")
        btn_eye.config(text="👁")

def apply_ui_state():
    t, f = THEMES[current_theme_key], THEMES[current_theme_key]["font"]
    is_cl = (current_theme_key == "classic")
    theme_lbl = tr("theme_to_classic") if current_theme_key == "modern" else tr("theme_to_modern")

    root.config(bg=t["bg"])
    top_bar.config(bg=t["panel"], relief=t["rel"], bd=t["bd"])
    lbl_brand.config(bg=t["panel"], fg=t["title"], font=(f, 11, "bold"))

    btn_lang.config(text=tr("lang_btn"), bg=t["sec_bg"], fg=t["sec_fg"], activebackground=t["btn_act"], activeforeground=t["title"], font=(f, 8, "bold"), relief=t["rel"], bd=t["bd"])
    btn_theme.config(text=theme_lbl, bg=t["sec_bg"], fg=t["sec_fg"], activebackground=t["btn_act"], activeforeground=t["title"], font=(f, 8, "bold"), relief=t["rel"], bd=t["bd"])

    frame_inputs.config(bg=t["bg"])
    api_hdr_frame.config(bg=t["bg"])
    lbl_api_title.config(text=tr("api_label"), bg=t["bg"], fg=t["fg"], font=(f, 9, "bold"))
    lbl_api_link.config(text=tr("api_help"), bg=t["bg"], fg=t["accent"], font=(f, 8, "underline"))
    api_row.config(bg=t["bg"])
    entry_api.config(bg=t["entry_bg"], fg=t["entry_fg"], insertbackground=t["entry_fg"], font=(f, 10), relief="sunken" if is_cl else "flat", bd=2 if is_cl else 4)
    btn_eye.config(bg=t["sec_bg"], fg=t["sec_fg"], activebackground=t["btn_act"], font=(f, 9), relief=t["rel"], bd=t["bd"])

    lbl_input_title.config(text=tr("profile_label"), bg=t["bg"], fg=t["fg"], font=(f, 9, "bold"))
    entry_profile.config(bg=t["entry_bg"], fg=t["entry_fg"], insertbackground=t["entry_fg"], font=(f, 10), relief="sunken" if is_cl else "flat", bd=2 if is_cl else 4)

    card_frame.config(bg=t["card"], relief="sunken" if is_cl else "flat", bd=2 if is_cl else 0)
    lbl_status.config(bg=t["card"], fg=t["status"], font=(f, 9))
    lbl_banner.config(bg=t["panel"], fg=t["status"], font=(f, 9), relief="sunken" if is_cl else "flat", bd=2 if is_cl else 0)
    if current_banner_img is None:
        lbl_banner.config(text=tr("banner_placeholder"))
    lbl_result.config(bg=t["card"], fg=t["title"], font=(f, 13, "bold"))
    lbl_progress.config(bg=t["card"], fg=t["accent"], font=(f, 10, "bold"))

    btn_frame.config(bg=t["bg"])
    btn_roll.config(text=tr("btn_roll"), bg=t["btn_bg"], fg=t["btn_fg"], activebackground=t["btn_act"], activeforeground=t["title"], font=(f, 10, "bold"), relief=t["rel"], bd=t["bd"])
    btn_completed.config(text=tr("btn_comp"), bg=t["sec_bg"], fg=t["sec_fg"], activebackground=t["btn_act"], activeforeground=t["title"], font=(f, 10, "bold"), relief=t["rel"], bd=t["bd"])

def toggle_theme():
    global current_theme_key
    current_theme_key = "classic" if current_theme_key == "modern" else "modern"
    apply_ui_state()
    save_config(entry_api.get().strip(), entry_profile.get().strip(), current_theme_key, current_lang)

def toggle_lang():
    global current_lang
    current_lang = "en" if current_lang == "ru" else "ru"
    lbl_status.config(text=tr("status_ready"))
    apply_ui_state()
    save_config(entry_api.get().strip(), entry_profile.get().strip(), current_theme_key, current_lang)

config = load_config()
current_theme_key = config.get("theme", "modern")
current_lang = config.get("lang", "ru")

root = tk.Tk()
root.title("STEAM // Randomizer 100%")
root.geometry("475x580")
root.resizable(False, False)

base_path = getattr(sys, "_MEIPASS", os.path.dirname(os.path.abspath(__file__)))
icon_path = os.path.join(base_path, "icon.ico")
if os.path.exists(icon_path):
    root.iconbitmap(icon_path)

top_bar = tk.Frame(root, padx=12, pady=10)
top_bar.pack(fill="x")
lbl_brand = tk.Label(top_bar, text="STEAM RANDOMIZER 100%")
lbl_brand.pack(side="left")

btn_lang = tk.Button(top_bar, command=toggle_lang, padx=7, pady=3, cursor="hand2")
btn_lang.pack(side="right", padx=(5, 0))
btn_theme = tk.Button(top_bar, command=toggle_theme, padx=7, pady=3, cursor="hand2")
btn_theme.pack(side="right")

frame_inputs = tk.Frame(root)
frame_inputs.pack(pady=(12, 6), padx=20, fill="x")

api_hdr_frame = tk.Frame(frame_inputs)
api_hdr_frame.pack(fill="x")
lbl_api_title = tk.Label(api_hdr_frame)
lbl_api_title.pack(side="left")
lbl_api_link = tk.Label(api_hdr_frame, cursor="hand2")
lbl_api_link.pack(side="right")
lbl_api_link.bind("<Button-1>", open_api_help)

api_row = tk.Frame(frame_inputs)
api_row.pack(fill="x", pady=(4, 8))
entry_api = tk.Entry(api_row, show="*")
entry_api.pack(side="left", fill="x", expand=True)
entry_api.insert(0, config.get("api_key", ""))
btn_eye = tk.Button(api_row, text="👁", command=toggle_api_visibility, padx=6, cursor="hand2")
btn_eye.pack(side="right", padx=(5, 0))

lbl_input_title = tk.Label(frame_inputs)
lbl_input_title.pack(anchor="w")
entry_profile = tk.Entry(frame_inputs)
entry_profile.pack(fill="x", pady=(4, 0))
entry_profile.insert(0, config.get("profile", ""))

card_frame = tk.Frame(root, padx=10, pady=10)
card_frame.pack(pady=8, padx=20, fill="both", expand=True)
lbl_status = tk.Label(card_frame, text=tr("status_ready"))
lbl_status.pack(pady=(0, 8))
lbl_banner = tk.Label(card_frame, width=55, height=11)
lbl_banner.pack(pady=2)
lbl_result = tk.Label(card_frame, text="—", wraplength=400)
lbl_result.pack(pady=(10, 4))
lbl_progress = tk.Label(card_frame, text="")
lbl_progress.pack(pady=(0, 4))

btn_frame = tk.Frame(root)
btn_frame.pack(pady=(4, 16), padx=20, fill="x")
btn_roll = tk.Button(btn_frame, command=start_roll, padx=14, pady=9, cursor="hand2")
btn_roll.pack(side="left", expand=True, fill="x", padx=(0, 5))
btn_completed = tk.Button(btn_frame, command=start_completed_scan, padx=14, pady=9, cursor="hand2")
btn_completed.pack(side="right", expand=True, fill="x", padx=(5, 0))

apply_ui_state()
root.mainloop()
