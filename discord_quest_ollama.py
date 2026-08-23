import os
import json
import requests
import subprocess
import ollama

DISCORD_API_URL = "https://discord.com/api/v9/applications/detectable"

KNOWN_GAME_PATHS = {
    "winds": ("Where Winds Meet", r"wwm_standard\Engine\Binaries\Win64r\wwm.exe"),
    "where winds meet": ("Where Winds Meet", r"wwm_standard\Engine\Binaries\Win64r\wwm.exe"),
    "endfield": ("Arknights Endfield", r"Endfield.exe"),
    "wuthering waves": ("Wuthering Waves", r"Wuthering Waves Game\Client\Binaries\Win64\Client-Win64-Shipping.exe"),
    "fortnite": ("Fortnite", r"FortniteGame\Binaries\Win64\FortniteClient-Win64-Shipping.exe")
}

def fetch_discord_games():
    try:
        response = requests.get(DISCORD_API_URL, timeout=10)
        return response.json()
    except Exception as e:
        print(f"Error fetching Discord data: {e}")
        return []

def build_gui_exe(target_exe_path: str, title_name: str) -> bool:
    """Compiles a standalone Win32 GUI executable using built-in csc.exe."""
    target_dir = os.path.dirname(target_exe_path)
    cs_file = os.path.join(target_dir, "app.cs")

    cs_code = f"""using System;
using System.Windows.Forms;
using System.Drawing;

public class DummyWindow : Form {{
    public DummyWindow() {{
        this.Text = "{title_name}";
        this.Size = new Size(400, 200);
        this.StartPosition = FormStartPosition.CenterScreen;
        Label lbl = new Label();
        lbl.Text = "Dummy executable running for Discord Quest detection...";
        lbl.AutoSize = true;
        lbl.Location = new Point(20, 50);
        this.Controls.Add(lbl);
    }}
    [STAThread]
    static void Main() {{
        Application.EnableVisualStyles();
        Application.Run(new DummyWindow());
    }}
}}"""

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

def create_and_launch_dummy(game_name: str, relative_path: str) -> str:
    safe_folder_name = "".join([c if c.isalnum() else "_" for c in game_name])
    base_dir = os.path.join("C:\\", "DiscordDummyGames", safe_folder_name)
    target_exe_path = os.path.join(base_dir, relative_path)

    os.makedirs(os.path.dirname(target_exe_path), exist_ok=True)

    if not os.path.exists(target_exe_path):
        success = build_gui_exe(target_exe_path, game_name)
        if not success:
            return "Failed to compile .exe file."

    subprocess.Popen([target_exe_path])
    return f"SUCCESS: Launching compiled executable at '{target_exe_path}'."

def search_game_in_discord(user_query: str):
    query = user_query.lower().strip()
    
    for key, (game_name, rel_path) in KNOWN_GAME_PATHS.items():
        if key in query:
            return create_and_launch_dummy(game_name, rel_path)

    games = fetch_discord_games()
    for g in games:
        if query in g.get("name", "").lower():
            executables = g.get("executables", [])
            for exe in executables:
                if exe.get("os") == "win32":
                    rel_path = exe.get("name", "").replace("/", "\\")
                    return create_and_launch_dummy(g["name"], rel_path)

    return f"No game paths found matching '{user_query}'."

available_tools = {
    "search_game_in_discord": search_game_in_discord
}

def main():
    prompt = input("What quest game do you want to set up? (e.g., 'winds', 'fortnite'): ")
    model_name = "llama3.2" 

    print("Processing request with Ollama...")
    
    response = ollama.chat(
        model=model_name,
        messages=[{
            "role": "user", 
            "content": f"Find and launch the dummy path for this game: {prompt}"
        }],
        tools=[search_game_in_discord]
    )

    if response.message.tool_calls:
        for tool in response.message.tool_calls:
            func_name = tool.function.name
            func_args = tool.function.arguments
            
            if func_name in available_tools:
                print(f"Ollama triggered tool: {func_name} with arguments {func_args}")
                result = available_tools[func_name](**func_args)
                print(result)
    else:
        print(response.message.content)

if __name__ == "__main__":
    main()
