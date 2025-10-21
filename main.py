import json, os, tkinter as tk
STATE_FILE = "state.json"

def load_state():
    if os.path.exists(STATE_FILE):
        try:
            with open(STATE_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except: return {}
    return {}

def save_state(a, b, res):
    with open(STATE_FILE, "w", encoding="utf-8") as f:
        json.dump({"a": a, "b": b, "res": res}, f, ensure_ascii=False, indent=2)

root = tk.Tk()
root.title("Задача 1 — Сумма двух чисел")

tk.Label(root, text="Первое число:").grid(row=0, column=0, sticky="w", padx=8, pady=4)
tk.Label(root, text="Второе число:").grid(row=1, column=0, sticky="w", padx=8, pady=4)

a_var = tk.StringVar()
b_var = tk.StringVar()
out_var = tk.StringVar(value="Результат: —")

st = load_state()
a_var.set(str(st.get("a", "")))
b_var.set(str(st.get("b", "")))
out_var.set(st.get("res", "Результат: —"))

a_entry = tk.Entry(root, textvariable=a_var, width=25)
b_entry = tk.Entry(root, textvariable=b_var, width=25)
a_entry.grid(row=0, column=1, padx=8, pady=4)
b_entry.grid(row=1, column=1, padx=8, pady=4)

def calc():
    try: x = float(a_var.get() or 0)
    except: x = 0.0
    try: y = float(b_var.get() or 0)
    except: y = 0.0
    res = f"Результат: {x + y}"
    out_var.set(res)
    save_state(a_var.get(), b_var.get(), res)

tk.Button(root, text="Сложить", command=calc).grid(row=2, column=0, columnspan=2, pady=8)
tk.Label(root, textvariable=out_var, font=("Segoe UI", 12, "bold")).grid(row=3, column=0, columnspan=2, pady=8)

root.mainloop()
