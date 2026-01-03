import tkinter as tk
from tkinter import ttk, messagebox
from A.router import translate

LANGS = ["hin_Deva", "spa_Latn", "eng_Latn", "lat_Latn"]

# ---------- Ventana principal ----------
root = tk.Tk()
root.title("Lingua — Traductor Multilingüe")
root.geometry("900x650")
root.resizable(False, False)
root.configure(bg="#f4f6f8")

# ---------- Estilos ----------
style = ttk.Style(root)
style.theme_use("clam")

style.configure("Card.TFrame", background="white")
style.configure("Title.TLabel", font=("Segoe UI", 20, "bold"), background="white")
style.configure("Section.TLabel", font=("Segoe UI", 11, "bold"), background="white")
style.configure("Text.TLabel", font=("Segoe UI", 10), background="white")

style.configure(
    "Primary.TButton",
    font=("Segoe UI", 11, "bold"),
    padding=10,
    background="#2563eb",
    foreground="white"
)
style.map(
    "Primary.TButton",
    background=[("disabled", "#94a3b8"), ("active", "#1e40af")]
)

# ---------- Card central ----------
card = ttk.Frame(root, style="Card.TFrame")
card.place(relx=0.5, rely=0.5, anchor="center", width=820, height=580)

# ---------- Título ----------
ttk.Label(card, text="Lingua", style="Title.TLabel").pack(pady=(20, 5))
ttk.Label(card, text="Traductor multilingüe con soporte para latín clásico", style="Text.TLabel").pack(pady=(0, 20))

# ---------- Entrada ----------
ttk.Label(card, text="Texto de entrada", style="Section.TLabel").pack(anchor="w", padx=30)
input_text = tk.Text(
    card,
    height=7,
    font=("Segoe UI", 11),
    wrap="word",
    bd=1,
    relief="solid"
)
input_text.pack(fill="x", padx=30, pady=(5, 15))

# ---------- Idiomas ----------
lang_frame = ttk.Frame(card, style="Card.TFrame")
lang_frame.pack(pady=10)

ttk.Label(lang_frame, text="Origen").grid(row=0, column=0, padx=10)
src_lang = ttk.Combobox(lang_frame, values=LANGS, state="readonly", width=15)
src_lang.set("spa_Latn")
src_lang.grid(row=0, column=1, padx=10)

ttk.Label(lang_frame, text="Destino").grid(row=0, column=2, padx=10)
tgt_lang = ttk.Combobox(lang_frame, values=LANGS, state="readonly", width=15)
tgt_lang.set("eng_Latn")
tgt_lang.grid(row=0, column=3, padx=10)

# ---------- Botón ----------
def unlock_button():
    translate_btn.config(state="normal", text="Traducir")

def on_translate():
    text = input_text.get("1.0", tk.END).strip()
    if not text:
        messagebox.showwarning("Aviso", "Por favor introduce un texto.")
        return

    translate_btn.config(state="disabled", text="Traduciendo…")
    root.update_idletasks()

    result = translate(text, src_lang.get(), tgt_lang.get())

    output_text.delete("1.0", tk.END)
    if result:
        output_text.insert(tk.END, result)
    else:
        output_text.insert(tk.END, "⏳ El servicio está ocupado. Inténtalo en unos segundos.")

    root.after(5000, unlock_button)

translate_btn = ttk.Button(
    card,
    text="Traducir",
    style="Primary.TButton",
    command=on_translate
)
translate_btn.pack(pady=20)

# ---------- Resultado ----------
ttk.Label(card, text="Resultado", style="Section.TLabel").pack(anchor="w", padx=30)
output_text = tk.Text(
    card,
    height=7,
    font=("Segoe UI", 11),
    wrap="word",
    bd=1,
    relief="solid"
)
output_text.pack(fill="x", padx=30, pady=(5, 20))

# ---------- Footer ----------
ttk.Label(
    card,
    text="© Lingua Translator — Interfaz profesional con Tkinter",
    font=("Segoe UI", 9),
    background="white",
    foreground="#6b7280"
).pack(pady=(0, 10))

root.mainloop()
