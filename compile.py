import sys, re, os, time, importlib

class EngCompiler:
    def __init__(self, filename):
        self.filename = filename
        self.output_file = filename.replace(".eng", ".py")
        
        self.package_vault = {
            'ai': ['torch', 'tensorflow', 'sklearn', 'transformers', 'keras', 'jax'],
            'data': ['pandas', 'numpy', 'matplotlib', 'seaborn', 'scipy', 'plotly'],
            'web': ['flask', 'django', 'fastapi', 'requests', 'urllib3', 'aiohttp'],
            'auto': ['bs4', 'selenium', 'playwright', 'pyautogui'],
            'space': ['rebound', 'astropy', 'skyfield'],
            'game': ['pygame', 'arcade', 'panda3d', 'pyopengl'],
            'system': ['psutil', 'shutil', 'pathlib', 'cryptography']
        }

    def check_packages(self, category):
        available = []
        missing = []
        for pkg in self.package_vault.get(category, []):
            try:
                if importlib.util.find_spec(pkg):
                    available.append(pkg)
                else:
                    missing.append(pkg)
            except:
                missing.append(pkg)
        return available, missing

    def ai_logic_guess(self, s):
        s = s.lower().strip()
        
        # --- 1. THE RECURSIVE PACKAGE SCANNER ---
        scan_map = {
            'ai': ['ai', 'neural', 'brain', 'model', 'learn', 'intelligence'],
            'data': ['data', 'analyze', 'graph', 'chart', 'math', 'plot'],
            'web': ['web', 'server', 'api', 'site', 'internet', 'backend'],
            'auto': ['scrape', 'automate', 'browser', 'extract', 'crawl'],
            'space': ['space', 'asteroid', 'orbit', 'tracker', 'nasa'],
            'game': ['game', 'play', 'sprite', 'physics', 'render'],
            'system': ['files', 'secure', 'encrypt', 'system', 'process']
        }

        for category, keywords in scan_map.items():
            if any(w in s for w in keywords):
                got, lost = self.check_packages(category)
                imports = "\n".join([f"import {p}" for p in got if p != 'bs4'])
                if 'bs4' in got: imports += "\nfrom bs4 import BeautifulSoup"
                return f"{imports}\nprint(\"--- [{category.upper()} SCAN] Found: {got} | Missing: {lost} ---\")"

        # --- 2. THE QUOTE-PROOF VOICE COMMAND ---
        if 'say' in s or 'speak' in s:
            clean_msg = s.replace('say ', '').replace('speak ', '').replace('"', '').replace("'", "")
            return f"os.system(\"say '{clean_msg}' &\")"

        # --- 3. THE PROFESSIONAL IDE UPGRADES ---
        if 'save button' in s:
            return (
                "from tkinter import filedialog\n"
                "def save_fn(event=None):\n"
                "    path = filedialog.asksaveasfilename(defaultextension='.eng', "
                "filetypes=[('Eng Files', '*.eng'), ('All Files', '*.*')])\n"
                "    if path:\n"
                "        with open(path, 'w') as f: f.write(editor.get('1.0', 'end'))\n"
                "        os.system(\"say 'saved' &\")\n"
                "s_btn = tk.Button(root, text='💾 SAVE (Cmd+S)', command=save_fn, highlightbackground='#1e1e1e'); s_btn.pack(side='left', padx=30)\n"
                "root.bind('<Command-s>', save_fn)"
            )

        if any(w in s for w in ['run', 'activate', 'button']):
            return (
                "def run_fn():\n"
                "    with open('temp_run.eng', 'w') as f: f.write(editor.get('1.0', 'end'))\n"
                "    root.destroy()\n"
                "    os.system('python3 compile.py temp_run.eng')\n"
                "r_btn = tk.Button(root, text='🚀 RUN & EXIT', command=run_fn, highlightbackground='#1e1e1e'); r_btn.pack(side='right', padx=30)"
            )

        # --- 4. THE EPIC IDE & GIMMICKS ---
        if 'window' in s:
            name = re.findall(r'"([^"]*)"', s)
            return f"root.title('{name[0] if name else 'Book of Winners 11.2'}')"
        
        if 'size' in s:
            nums = re.findall(r'\d+', s)
            if len(nums) >= 2: return f"root.geometry('{nums[0]}x{nums[1]}')"
            
        if any(w in s for w in ['paint', 'color', 'background', 'theme']):
            c = "#1e1e1e" if any(x in s for x in ["dark", "black", "grey", "gray"]) else "white"
            return f"root.configure(bg='{c}')"

        if 'writing box' in s:
            return ("editor = tk.Text(root, bg='#121212', fg='white', insertbackground='white', "
                    "font=('Menlo', 16), padx=15, pady=15, borderwidth=0, undo=True)\neditor.pack(expand=True, fill='both', padx=20, pady=20)")

        if 'wait' in s or 'loop' in s: return "root.mainloop()"

        if any(sym in s for sym in ['+', '-', '*', '/', '==', '=']):
            return f"try: {s.replace('set ', '').replace('to ', '=')}\nexcept: pass"

        return "pass"

    def compile(self):
        print(f"--- [v11.2 BOOK OF WINNERS: MEGA-SCANNER STARTING] ---")
        try:
            with open(self.filename, 'r') as f: lines = f.readlines()
            with open(self.output_file, 'w') as f:
                f.write("import os, time, tkinter as tk, re, importlib\n")
                f.write("if os.path.exists('/Users/canaan/miniforge3/lib/tcl8.6'):\n")
                f.write("    os.environ['TCL_LIBRARY'] = '/Users/canaan/miniforge3/lib/tcl8.6'\n\n")
                f.write("root = tk.Tk()\n") 
                for line in lines:
                    if line.strip(): f.write(self.ai_logic_guess(line) + "\n")
                f.write("\nif 'root' in globals() and root:\n    root.mainloop()")
            print(f"--- [SUCCESS] COMPILATION FINISHED ---")
            os.system(f"python3 {self.output_file}")
        except Exception as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        EngCompiler(sys.argv[1]).compile()