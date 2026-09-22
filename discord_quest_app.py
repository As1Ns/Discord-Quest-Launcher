import json
import urllib.request
import tkinter.messagebox as messagebox
import threading
import webbrowser

CURRENT_VERSION = "v1.0.0"  # Update this whenever you release a new version

def check_for_updates():
    try:
        url = "https://api.github.com/repos/As1Ns/Discord-Quest-Launcher/releases/latest"
        req = urllib.request.Request(
            url, 
            headers={"User-Agent": "DiscordQuestLauncher-App"}
        )
        
        with urllib.request.urlopen(req, timeout=3) as response:
            data = json.loads(response.read().decode())
            latest_version = data.get("tag_name")
            release_url = data.get("html_url")
            
            if latest_version and latest_version != CURRENT_VERSION:
                answer = messagebox.askyesno(
                    "Update Available", 
                    f"A new version ({latest_version}) is available!\nWould you like to open the download page?"
                )
                if answer:
                    webbrowser.open(release_url)
    except Exception:
        # Fails silently if offline or API times out so it never breaks your app
        pass
        
import os
import requests
import subprocess
import tkinter as tk
from tkinter import ttk, messagebox

DISCORD_API_URL = "https://discord.com/api/v9/applications/detectable"

KNOWN_GAME_PATHS = {
    "2XKO": r"2XKO\Live\Lion\Binaries\Win64\Lion-Win64-Shipping.exe",
    "Arc Raiders": r"Arc Raiders\PioneerGame.exe",
    "Arena Breakout Infinite": r"Arena Breakout Infinite\ABInfinite\Binaries\Win64\UAGame.exe",
    "Arknights Endfield": r"Arknights Endfield\EndField Game\Endfield.exe",
    "Battlefield 6": r"Battlefield 6\bf6.exe",
    "Blue Protocol Star Resonance": r"Blue Protocol Star Resonance\bpsr\BPSR_STEAM.exe",
    "Call of Duty 4: Modern Warfare (2007)": r"Call of Duty 4 Modern Warfare\iw3sp.exe",
    "Call of Duty: Modern Warfare (2019)": r"Call of Duty Modern Warfare\ModernWarfare.exe",
    "Call of Duty: Modern Warfare II": r"Call of Duty HQ\cod.exe",
    "Call of Duty: Modern Warfare 4": r"Call of Duty HQ\cod.exe",
    "Comet Browser": r"Comet\Perplexity\Comet\Application\comet.exe",
    "Delta Force": r"Delta Force\Game\DeltaForce\Binaries\Win64\DeltaForceClient-Win64-Shipping.exe",
    "Destiny 2": r"Destiny 2\destiny2.exe",
    "Duet Night Abyss": r"Duet Night Abyss\EM-Win64-Shipping.exe",
    "EA Sports FC 26": r"EA SPORTS FC 26\FC26.exe",
    "EMPULSE": r"EMPULSE Demo\Orion\Binaries\Win64\OrionClient-Win64-Shipping.exe",
    "Enginefall": r"Enginefall Demo\Coltrane\Binaries\Win64\ColtraneClient-Win64-Shipping.exe",
    "Escape The Backrooms": r"Win64\Backrooms-Win64-Shipping.exe",
    "EVE Online": r"Eve Online\exefile.exe",
    "Fallout 4": r"Fallout 4\Fallout4.exe",
    "Fallout 76": r"Fallout76\Fallout76.exe",
    "Fortnite": r"Fortnite\FortniteGame\Binaries\Win64\FortniteClient-Win64-Shipping.exe",
    "Genshin Impact": r"Genshin Impact\Genshin Impact game\GenshinImpact.exe",
    "GearUP": r"Gearup_ball.exe",
    "GODDESS OF VICTORY: NIKKE": r"NIKKE\NIKKE\Game\nikke.exe",
    "Grounded 2": r"Grounded 2\WinGRTS\Grounded2-WinGRTS-Shipping.exe",
    "Helldivers 2": r"Helldivers 2\bin\helldivers2.exe",
    "Highguard": r"Highguard\Win64\HighguardClient-Win64-Shipping.exe",
    "Honkai: Star Rail": r"Star Rail\Games\StarRail.exe",
    "Hunt: Showdown 1896": r"Hunt Showdown\bin\win_x64\HuntGame.exe",
    "Marvel Rivals":r"Win64\Marvel-Win64-Shipping.exe",
    "Marvel Tokon: Fighting Souls": r"MTFS\Binaries\Win64\MTFSSteam-Win64-Shipping.exe",
    "NTE: Neverness to Everness": r"Neverness To Everness\Client\WindowsNoEditor\HT\Binaries\Win64\HTGame.exe",
    "OldSchool RuneScape": r"win64\osclient.exe",
    "Once Human": r"Once Human\ONCE_HUMAN.exe",
    "Opera": r"Opera GX\opera.exe",
    "Path of Exile 2": r"Grinding Gear Games\Path of Exile 2\pathofexile.exe",
    "PUBG: Battlegrounds": r"PUBG\TslGame\Binaries\Win64\TslGame.exe",
    "Pragmata": r"PRAGMATA SKETCHBOOK\PRAGMATA_SKETCHBOOK.exe",
    "RAID: Shadow Legends": r"RAID Shadow Legends\Raid.exe",
    "Risk of Rain 2": r"Risk of Rain 2\Risk of Rain 2.exe",
    "Roblox": r"Roblox\Versions\version-xxxxxxxx\RobloxPlayerBeta.exe",
    "Ragnarok: The New World": r"roworld\game.exe",
    "Rune Dice": r"Rune Dice\Rune Dice.exe",
    "RuneScape": r"win64\runescape.exe",
    "Shift At Midnight": r"Shift At Midnight Demo\ShiftAtMidnight.exe",
    "skate.": r"skate\skate.exe",
    "STALZONE": r"bin\stalcraftw.exe",
    "Storm Lancers": r"Storm Lancers Demo\StormLancersDemo.exe",
    "Summoners War": r"Summoners War\common\Summoners War\SummonersWar.exe",
    "Terminull Brigade": r"TerminullBrigade\Project Rogueteers\Rogueteers\Binaries\Win64\Rouge-Win64-Shipping.exe",
    "The Mound: Omen of Cthulhu": r"The Mound Omen of Cthulhu\Binaries\Win64\TheMound-Win64-Shipping.exe",
    "Torchlight Infinite": r"Torchlight_Infinite\UE_game\Binaries\Win64\Torchlight_Infinite.exe",
    "Umamusume: Pretty Derby": r"UmamusumePrettyDerby\UmamusumePrettyDerby.exe",
    "VALORANT": r"Riot Games\VALORANT\live\ShooterGame\Binaries\Win64\VALORANT-Win64-Shipping.exe",
    "Vindictus": r"Vindictus\Vindictus_x64.exe",
    "Where Winds Meet": r"wwm_standard\Engine\Binaries\Win64r\wwm.exe",
    "World of Tanks: HEAT": r"WoT HEAT\wgcs_api.exe",
    "World of Warcraft: Midnight": r"World of Warcraft\_retail_\Wow.exe",
    "Wuthering Waves": r"Wuthering Waves\Wuthering Waves Game\Client\Binaries\Win64\Wuthering Waves.exe",
    "Yu-Gi-Oh! Master Duel": r"Yu-Gi-Oh! Master Duel\masterduel.exe",
    "Zenless Zone Zero": r"ZenlessZoneZero Game\ZenlessZoneZero.exe",
    "Dragonheir: Silent Gods": r"Dragonheir Silent Gods\Dragonheir.exe",
    "Aniimo": r"Aniimo.exe",
    "OldSchool RuneScape": r"Old School RuneScape\bin\win64\osclient.exe",
    "War Thunder": r"aces.exe",
    "Wizard101": r"wizard101.exe",
    "Apex Legends": r"apex legends\r5apex.exe",
    "Gravebound": r"gravebound.exe"
}
def create_steam_manifest(base_dir: str):
    # Target Steam's real steamapps root folder directly
    steamapps_dir = r"C:\Program Files (x86)\Steam\steamapps"
    manifest_path = os.path.join(steamapps_dir, "appmanifest_3787240.acf")
    manifest_content = f""""AppState"
{
    "appid"       "3787240"
    "name"        "MARVEL Tōkon: Fighting Souls"
    "installdir"  "MTFS"
}
"""
    os.makedirs(steamapps_dir, exist_ok=True)
    with open(manifest_path, "w", encoding="utf-8") as f:
        f.write(manifest_content)

def build_gui_exe(target_exe_path: str, title_name: str) -> bool:
    target_dir = os.path.dirname(target_exe_path)
    cs_file = os.path.join(target_dir, "app.cs")
    
    cs_code = f"""using System;
using System.Windows.Forms;
using System.Drawing;

public class DummyWindow : Form {{
    public DummyWindow() {{
        this.Text = "{title_name}";
        this.Size = new Size(400, 300);
        Label lbl = new Label();
        lbl.Text = "Running dummy process for {title_name}";
        lbl.Location = new Point(50, 100);
        lbl.AutoSize = true;
        this.Controls.Add(lbl);
    }}
    [STAThread]
    public static void Main() {{
        Application.EnableVisualStyles();
        Application.SetCompatibleTextRenderingDefault(false);
        Application.Run(new DummyWindow());
    }}
}}
"""

    with open(cs_file, "w", encoding="utf-8") as f:
        f.write(cs_code)
        
    csc_path = r"C:\Windows\Microsoft.NET\Framework64\v4.0.30319\csc.exe"
    if not os.path.exists(csc_path):
        csc_path = "csc"

    cmd = [csc_path, "/target:winexe", f"/out:{target_exe_path}", cs_file]
    subprocess.run(cmd, capture_output=True, text=True)
    return os.path.exists(target_exe_path)
        

def launch_game_dummy(user_query):
    rel_path = None
    game_name = user_query

    for key, path in KNOWN_GAME_PATHS.items():
        if key.lower() == user_query or user_query in key.lower():
            game_name = key
            rel_path = path
            break

    if not rel_path:
        messagebox.showerror("Not Found", f"Could not find path layout for '{user_query}'.")
        return

    safe_folder_name = "".join([c if c.isalnum() else "_" for c in game_name])
    base_dir = r"C:\Program Files (x86)\Steam\steamapps\common\MTFS"
    target_exe_path = os.path.join(base_dir, rel_path)

    os.makedirs(os.path.dirname(target_exe_path), exist_ok=True)

    if "tokon" in user_query.lower() or "marvel" in user_query.lower():
        create_steam_manifest(base_dir)

    if not os.path.exists(target_exe_path):
        success = build_gui_exe(target_exe_path, game_name)
        if not success:
            messagebox.showerror("Build Error", "Failed to compile dummy binary.")
            return

    subprocess.Popen([target_exe_path])
    messagebox.showinfo("Success", f"Launched dummy executable for {game_name}!\nPath: {target_exe_path}")


    



    with open(cs_file, "w") as f:
        f.write(cs_code)

    csc_path = r"C:\Windows\Microsoft.NET\Framework64\v4.0.30319\csc.exe"
    if not os.path.exists(csc_path):
        csc_path = r"C:\Windows\Microsoft.NET\Framework\v4.0.30319\csc.exe"

    if os.path.exists(csc_path):
        subprocess.run(
            [csc_path, "/target:winexe", f"/out:{target_exe_path}", cs_file],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL
        )
        if os.path.exists(cs_file):
            os.remove(cs_file)

    return os.path.exists(target_exe_path)

def launch_game_dummy(user_query: str):
    query = user_query.lower().strip()
    if not query:
        messagebox.showwarning("Input Error", "Please enter a game name.")
        return

    rel_path = None
    game_name = user_query

    for key, path in KNOWN_GAME_PATHS.items():
        if key.lower() == query or query in key.lower():
            game_name = key
            rel_path = path
            break

    if not rel_path:
        messagebox.showerror("Not Found", f"Could not find path layout for '{user_query}'.")
        return

    safe_folder_name = "".join([c if c.isalnum() else "_" for c in game_name])
    base_dir = os.path.join("C:\\", "DiscordDummyGames", safe_folder_name)
    target_exe_path = os.path.join(base_dir, rel_path)

    os.makedirs(os.path.dirname(target_exe_path), exist_ok=True)

    if "tokon" in query or "marvel" in query:
        create_steam_manifest(base_dir)

    if not os.path.exists(target_exe_path):
        success = build_gui_exe(target_exe_path, game_name)
        if not success:
            messagebox.showerror("Build Error", "Failed to compile dummy binary.")
            return

    subprocess.Popen([target_exe_path])
    messagebox.showinfo("Success", f"Launched dummy executable for {game_name}!\nPath: {target_exe_path}")

root = tk.Tk()
root.title("Discord Quest Launcher")
root.geometry("450x460")
root.resizable(False, False)

style = ttk.Style()
style.theme_use("clam")

is_dark = tk.BooleanVar(value=False)

def update_theme():
    if is_dark.get():
        bg = "#1e1e2e"
        fg = "#cdd6f4"
        entry_bg = "#313244"
        select_bg = "#45475a"
        btn_bg = "#45475a"
        btn_fg = "#ffffff"
    else:
        bg = "#f0f0f0"
        fg = "#000000"
        entry_bg = "#ffffff"
        select_bg = "#0078d7"
        btn_bg = "#e1e1e1"
        btn_fg = "#000000"

    root.configure(bg=bg)
    frame.configure(style="TFrame")
    
    style.configure("TFrame", background=bg)
    style.configure("TLabel", background=bg, foreground=fg)
    style.configure("TCheckbutton", background=bg, foreground=fg)
    style.configure("TButton", background=btn_bg, foreground=btn_fg)
    
    entry_game.configure(bg=entry_bg, fg=fg, insertbackground=fg)
    listbox.configure(bg=entry_bg, fg=fg, selectbackground=select_bg, selectforeground="#ffffff")

frame = ttk.Frame(root, padding="15")
frame.pack(fill=tk.BOTH, expand=True)

header_frame = ttk.Frame(frame)
header_frame.pack(fill=tk.X, pady=(0, 10))

ttk.Label(header_frame, text="Discord Quest Game Launcher", font=("Segoe UI", 12, "bold")).pack(side=tk.LEFT)
chk_dark = ttk.Checkbutton(header_frame, text="Dark Mode", variable=is_dark, command=update_theme)
chk_dark.pack(side=tk.RIGHT)

ttk.Label(frame, text="Search Game:").pack(anchor="w")
entry_game = tk.Entry(frame, font=("Segoe UI", 10), bd=1, relief="solid")
entry_game.pack(fill=tk.X, pady=(2, 10))

btn_launch = ttk.Button(frame, text="Launch Game Dummy", command=lambda: launch_game_dummy(entry_game.get()))
btn_launch.pack(fill=tk.X, pady=(0, 15))

ttk.Label(frame, text="Game Suggestions:").pack(anchor="w")

list_frame = ttk.Frame(frame)
list_frame.pack(fill=tk.BOTH, expand=True, pady=(2, 5))

scrollbar = ttk.Scrollbar(list_frame, orient="vertical")
listbox = tk.Listbox(list_frame, height=8, font=("Segoe UI", 9), bd=1, relief="solid", yscrollcommand=scrollbar.set)
scrollbar.config(command=listbox.yview)

scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

all_games = sorted(KNOWN_GAME_PATHS.keys())

def populate_list(games):
    listbox.delete(0, tk.END)
    for game in games:
        listbox.insert(tk.END, game)

populate_list(all_games)

def filter_suggestions(event):
    query = entry_game.get().lower().strip()
    if not query:
        populate_list(all_games)
    else:
        filtered = [g for g in all_games if query in g.lower()]
        populate_list(filtered)

entry_game.bind('<KeyRelease>', filter_suggestions)

def on_select(evt):
    w = evt.widget
    if w.curselection():
        index = int(w.curselection()[0])
        value = w.get(index)
        entry_game.delete(0, tk.END)
        entry_game.insert(0, value)

listbox.bind('<<ListboxSelect>>', on_select)

lbl_credit = ttk.Label(frame, text="Created by blaster_tho on discord", font=("Segoe UI", 8, "italic"))
lbl_credit.pack(anchor="e", pady=(8, 0))

update_theme()
threading.Thread(target=check_for_updates, daemon=True).start()
root.mainloop()
