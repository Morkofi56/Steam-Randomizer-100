import tkinter as tk
from tkinter import messagebox
import urllib.request, urllib.parse, urllib.error
import random, threading, json, io, os, sys, re, webbrowser
from PIL import Image, ImageTk

CONFIG_FILE = "steam_randomizer_config.json"
cached_games, last_steam_id, current_banner_img = [], "", None

THEMES = {
    "modern": {
        "switch": "🎨 Тема: Steam 2003 (CS 1.6)",
        "bg": "#1b2838", "panel": "#171a21", "card": "#2a475e",
        "fg": "#c7d5e0", "title": "#ffffff", "accent": "#66c0f4", "status": "#8f98a0",
        "entry_bg": "#2a3f5a", "entry_fg": "#ffffff",
        "btn_bg": "#5c7e10", "btn_fg": "#ffffff", "btn_act": "#75b022",
        "sec_bg": "#2a475e", "sec_fg": "#66c0f4", "font": "Segoe UI", "rel": "flat", "bd": 0
    },
    "classic": {
        "switch": "🎨 Тема: Современный Steam",
        "bg": "#4c5844", "panel": "#3e4637", "card": "#3e4637",
        "fg": "#d8ded3", "title": "#c4b550", "accent": "#c4b550", "status": "#a0aa95",
        "entry_bg": "#3e4637", "entry_fg": "#d8ded3",
        "btn_bg": "#4c5844", "btn_fg": "#d8ded3", "btn_act": "#5a6850",
        "sec_bg": "#4c5844", "sec_fg": "#c4b550", "font": "Tahoma", "rel": "raised", "bd": 2
    }
}

def load_config():
    if os.path.exists(CONFIG_FILE):
        try:
            with open(CONFIG_FILE, "r", encoding="utf-8") as f:
                d = json.load(f)
                if d.get("theme") not in THEMES:
                    d["theme"] = "modern"
                return d
        except Exception:
            pass
    return {"api_key": "", "profile": "", "theme": "modern"}

def save_config(api_key, profile, theme):
    try:
        with open(CONFIG_FILE, "w", encoding="utf-8") as f:
            json.dump({"api_key": api_key, "profile": profile, "theme": theme}, f)
    except Exception:
        pass

def api_get(api_key, iface, method, ver, params):
    params.update({"key": api_key, "format": "json"})
    host = "https://" + "api." + "steampowered.com"
    url = f"{host}/{iface}/{method}/{ver}/?{urllib.parse.urlencode(params)}"
    req = urllib.request.Request(url, headers={"User-Agent": "SteamRandomizer/3.0"})
    try:
        with urllib.request.urlopen(req, timeout=15) as r:
            return json.loads(r.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        if e.code == 403:
            raise ValueError("Ошибка доступа (403). Проверьте правильность введённого Steam Web API Key.")
        if e.code == 429:
            raise ValueError("Слишком много запросов (429). Подождите пару минут.")
        raise ValueError(f"Ошибка сервера Steam: HTTP {e.code}")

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
    raise ValueError(f"Профиль «{user_input}» не найден.")

def get_owned_games(api_key, steam_id):
    games = api_get(api_key, "IPlayerService", "GetOwnedGames", "v0001", {
        "steamid": steam_id, "include_appinfo": 1, "include_played_free_games": 1
    }).get("response", {}).get("games", [])
    if not games:
        raise ValueError("Список игр пуст. Откройте «Доступ к игровой информации» в настройках приватности Steam.")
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
            root.after(0, lambda n=name: lbl_status.config(text=f"Проверяю ({len(cached_games)} игр): {n}..."))

            counts = get_ach_counts(api_key, steam_id, appid)
            if counts is not None and counts[0] < counts[1]:
                unlocked, total = counts
                root.after(0, lambda n=name: lbl_status.config(text=f"Загружаю баннер: {n}..."))
                pil_img = fetch_banner(appid)
                def _show(n=name, u=unlocked, t=total, im=pil_img):
                    global current_banner_img
                    lbl_status.config(text="ПОДХОДЯЩАЯ ИГРА НАЙДЕНА:")
                    lbl_result.config(text=n)
                    lbl_progress.config(text=f"Достижения: {u} из {t} ({round(u / t * 100, 1)}%)")
                    if im:
                        current_banner_img = ImageTk.PhotoImage(im)
                        lbl_banner.config(image=current_banner_img, text="", width=400, height=187)
                    else:
                        current_banner_img = None
                        lbl_banner.config(image="", text="[ Обложка недоступна ]", width=55, height=11)
                    set_buttons_state(tk.NORMAL)
                root.after(0, _show)
                return

        root.after(0, lambda: (lbl_status.config(text="Поиск завершен"), lbl_result.config(text="Подходящих игр не найдено!"), set_buttons_state(tk.NORMAL)))
    except Exception as e:
        err = str(e)
        root.after(0, lambda: (messagebox.showerror("Ошибка", err), lbl_status.config(text="Произошла ошибка"), set_buttons_state(tk.NORMAL)))

def show_completed_window(completed_list):
    t, f = THEMES[current_theme_key], THEMES[current_theme_key]["font"]
    is_cl = (current_theme_key == "classic")
    win = tk.Toplevel(root)
    win.title(f"Пройдено на 100% ({len(completed_list)})")
    win.geometry("430x420")
    win.resizable(False, False)
    win.config(bg=t["bg"])

    hdr = tk.Label(win, text=f"🏆 ИГРЫ НА 100% — ВСЕГО: {len(completed_list)}", bg=t["panel"], fg=t["title"], font=(f, 10, "bold"), pady=10)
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
        lb.insert(tk.END, " Игр, пройденных на 100%, пока не найдено.")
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
            root.after(0, lambda idx=i, n=name: lbl_status.config(text=f"Сканирую [{idx}/{total_games}]: {n}..."))
            counts = get_ach_counts(api_key, steam_id, appid)
            if counts is not None and counts[0] == counts[1]:
                completed.append((name, counts[1]))

        def _done():
            lbl_status.config(text=f"Готово! Найдено игр на 100%: {len(completed)}")
            set_buttons_state(tk.NORMAL)
            show_completed_window(completed)
        root.after(0, _done)
    except Exception as e:
        err = str(e)
        root.after(0, lambda: (messagebox.showerror("Ошибка", err), lbl_status.config(text="Произошла ошибка"), set_buttons_state(tk.NORMAL)))

def validate_and_run(worker_fn, start_msg):
    api_key = entry_api.get().strip()
    prof = entry_profile.get().strip()
    if not api_key:
        messagebox.showwarning("Внимание", "Введите ваш Steam Web API Key.\nПолучить его можно по ссылке «Где взять ключ?».")
        return
    if not prof:
        messagebox.showwarning("Внимание", "Введите SteamID64, короткий ID или ссылку на профиль Steam.")
        return
    save_config(api_key, prof, current_theme_key)
    set_buttons_state(tk.DISABLED)
    lbl_status.config(text=start_msg)
    threading.Thread(target=worker_fn, args=(api_key, prof), daemon=True).start()

def start_roll():
    lbl_result.config(text="...")
    lbl_progress.config(text="")
    validate_and_run(find_random_game, "Определяю профиль и загружаю библиотеку...")

def start_completed_scan():
    validate_and_run(scan_all_completed, "Загружаю библиотеку для поиска 100% игр...")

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

def apply_theme(key):
    global current_theme_key
    current_theme_key = key
    t, f = THEMES[key], THEMES[key]["font"]
    is_cl = (key == "classic")
    root.config(bg=t["bg"])
    top_bar.config(bg=t["panel"], relief=t["rel"], bd=t["bd"])
    lbl_brand.config(bg=t["panel"], fg=t["title"], font=(f, 11, "bold"))
    btn_theme.config(text=t["switch"], bg=t["sec_bg"], fg=t["sec_fg"], activebackground=t["btn_act"], activeforeground=t["title"], font=(f, 8, "bold"), relief=t["rel"], bd=t["bd"])

    frame_inputs.config(bg=t["bg"])
    api_hdr_frame.config(bg=t["bg"])
    lbl_api_title.config(bg=t["bg"], fg=t["fg"], font=(f, 9, "bold"))
    lbl_api_link.config(bg=t["bg"], fg=t["accent"], font=(f, 8, "underline"))
    api_row.config(bg=t["bg"])
    entry_api.config(bg=t["entry_bg"], fg=t["entry_fg"], insertbackground=t["entry_fg"], font=(f, 10), relief="sunken" if is_cl else "flat", bd=2 if is_cl else 4)
    btn_eye.config(bg=t["sec_bg"], fg=t["sec_fg"], activebackground=t["btn_act"], font=(f, 9), relief=t["rel"], bd=t["bd"])

    lbl_input_title.config(bg=t["bg"], fg=t["fg"], font=(f, 9, "bold"))
    entry_profile.config(bg=t["entry_bg"], fg=t["entry_fg"], insertbackground=t["entry_fg"], font=(f, 10), relief="sunken" if is_cl else "flat", bd=2 if is_cl else 4)

    card_frame.config(bg=t["card"], relief="sunken" if is_cl else "flat", bd=2 if is_cl else 0)
    lbl_status.config(bg=t["card"], fg=t["status"], font=(f, 9))
    lbl_banner.config(bg=t["panel"], fg=t["status"], font=(f, 9), relief="sunken" if is_cl else "flat", bd=2 if is_cl else 0)
    lbl_result.config(bg=t["card"], fg=t["title"], font=(f, 13, "bold"))
    lbl_progress.config(bg=t["card"], fg=t["accent"], font=(f, 10, "bold"))

    btn_frame.config(bg=t["bg"])
    btn_roll.config(bg=t["btn_bg"], fg=t["btn_fg"], activebackground=t["btn_act"], activeforeground=t["title"], font=(f, 10, "bold"), relief=t["rel"], bd=t["bd"])
    btn_completed.config(bg=t["sec_bg"], fg=t["sec_fg"], activebackground=t["btn_act"], activeforeground=t["title"], font=(f, 10, "bold"), relief=t["rel"], bd=t["bd"])

def toggle_theme():
    nxt = "classic" if current_theme_key == "modern" else "modern"
    apply_theme(nxt)
    save_config(entry_api.get().strip(), entry_profile.get().strip(), nxt)

# === Запуск окна ===
config = load_config()
current_theme_key = config.get("theme", "modern")

root = tk.Tk()
root.title("STEAM // Randomizer 100%")
root.geometry("460x580")
root.resizable(False, False)

base_path = getattr(sys, "_MEIPASS", os.path.dirname(os.path.abspath(__file__)))
icon_path = os.path.join(base_path, "icon.ico")
if os.path.exists(icon_path):
    root.iconbitmap(icon_path)

top_bar = tk.Frame(root, padx=14, pady=10)
top_bar.pack(fill="x")
lbl_brand = tk.Label(top_bar, text="STEAM RANDOMIZER 100%")
lbl_brand.pack(side="left")
btn_theme = tk.Button(top_bar, command=toggle_theme, padx=8, pady=3, cursor="hand2")
btn_theme.pack(side="right")

frame_inputs = tk.Frame(root)
frame_inputs.pack(pady=(12, 6), padx=20, fill="x")

api_hdr_frame = tk.Frame(frame_inputs)
api_hdr_frame.pack(fill="x")
lbl_api_title = tk.Label(api_hdr_frame, text="Steam Web API Key:")
lbl_api_title.pack(side="left")
lbl_api_link = tk.Label(api_hdr_frame, text="Где взять ключ?", cursor="hand2")
lbl_api_link.pack(side="right")
lbl_api_link.bind("<Button-1>", open_api_help)

api_row = tk.Frame(frame_inputs)
api_row.pack(fill="x", pady=(4, 8))
entry_api = tk.Entry(api_row, show="*")
entry_api.pack(side="left", fill="x", expand=True)
entry_api.insert(0, config.get("api_key", ""))
btn_eye = tk.Button(api_row, text="👁", command=toggle_api_visibility, padx=6, cursor="hand2")
btn_eye.pack(side="right", padx=(5, 0))

lbl_input_title = tk.Label(frame_inputs, text="SteamID64 или ссылка на профиль:")
lbl_input_title.pack(anchor="w")
entry_profile = tk.Entry(frame_inputs)
entry_profile.pack(fill="x", pady=(4, 0))
entry_profile.insert(0, config.get("profile", ""))

card_frame = tk.Frame(root, padx=10, pady=10)
card_frame.pack(pady=8, padx=20, fill="both", expand=True)
lbl_status = tk.Label(card_frame, text="Введите API-ключ, профиль и выберите действие")
lbl_status.pack(pady=(0, 8))
lbl_banner = tk.Label(card_frame, text="[ Здесь появится обложка игры ]", width=55, height=11)
lbl_banner.pack(pady=2)
lbl_result = tk.Label(card_frame, text="—", wraplength=400)
lbl_result.pack(pady=(10, 4))
lbl_progress = tk.Label(card_frame, text="")
lbl_progress.pack(pady=(0, 4))
btn_frame = tk.Frame(root)
btn_frame.pack(pady=(4, 16), padx=20, fill="x")
btn_roll = tk.Button(btn_frame, text="🎲 СЛУЧАЙНАЯ ИГРА", command=start_roll, padx=14, pady=9, cursor="hand2")
btn_roll.pack(side="left", expand=True, fill="x", padx=(0, 5))
btn_completed = tk.Button(btn_frame, text="🏆 ИГРЫ НА 100%", command=start_completed_scan, padx=14, pady=9, cursor="hand2")
btn_completed.pack(side="right", expand=True, fill="x", padx=(5, 0))
apply_theme(current_theme_key)
root.mainloop()
