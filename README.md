# ⚙️ EverySM Compiler Engine (compile.py)
**Version 11.2 - The "Book of Winners" Edition**

This is the core logic engine for the EngProgram. It acts as a recursive, context-aware translator that converts natural English instructions into high-performance Python code.

## 🧠 How It Works
The compiler uses a **Recursive Logic Scanner**. Unlike traditional compilers that use rigid parsers, `compile.py` scans for intent keywords and maps them to functional "Code Blocks."

### The 4-Layer Processing Pipeline:
1. **Package Vault Scan:** Detects keywords like "AI", "Space", or "Web" and automatically imports the necessary libraries (`torch`, `astropy`, `requests`, etc.).
2. **Environment Healing:** Automatically detects if it's running on a MacBook (M1/M2/M3) and fixes the `Tcl/Tk` paths for GUI stability.
3. **Logic Mapping:** Converts commands like `Create a Window` or `Say "Hello"` into standard Python/Tkinter/System calls.
4. **Auto-Execution:** Immediately compiles the `.eng` file into a `.py` file and executes it.

## 🛠 Technical Usage

To compile any English script:
```bash
python3 compile.py your_script.eng
