# Install first: pip install deep-translator

import tkinter as tk
from tkinter import ttk, messagebox
from deep_translator import GoogleTranslator

# Language name to code mapping
LANGUAGES = {
    "French": "fr",
    "Spanish": "es",
    "German": "de",
    "Hindi": "hi",
    "Chinese (Simplified)": "zh-CN",
    "Japanese": "ja",
    "Russian": "ru",
    "Arabic": "ar",
    "Portuguese": "pt",
    "Italian": "it",
    "Korean": "ko",
    "Dutch": "nl",
    "Turkish": "tr",
    "Polish": "pl"
}

def translate_text():
    text = txt_input.get("1.0", tk.END).strip()
    if not text:
        messagebox.showwarning("Input error", "Please enter text to translate.")
        return

    target_lang_name = lang_var.get()
    if not target_lang_name or target_lang_name not in LANGUAGES:
        messagebox.showwarning("Input error", "Please select a target language.")
        return

    target_lang_code = LANGUAGES[target_lang_name]

    try:
        translated = GoogleTranslator(target=target_lang_code).translate(text)
        txt_output.config(state=tk.NORMAL)
        txt_output.delete("1.0", tk.END)
        txt_output.insert(tk.END, translated)
        txt_output.config(state=tk.DISABLED)
    except Exception as e:
        messagebox.showerror("Translation error", str(e))

# GUI setup
root = tk.Tk()
root.title("Dynamic AI Translator")
root.geometry("600x450")

# Input label and text box
ttk.Label(root, text="Enter text to translate:").pack(pady=(10, 0))
txt_input = tk.Text(root, height=8, wrap=tk.WORD)
txt_input.pack(fill=tk.BOTH, padx=10, pady=5)

# Target language label and dropdown
ttk.Label(root, text="Select target language:").pack(pady=(10, 0))
lang_var = tk.StringVar()
lang_dropdown = ttk.Combobox(root, textvariable=lang_var, values=list(LANGUAGES.keys()), state="readonly")
lang_dropdown.pack(padx=10, pady=5)
lang_dropdown.current(0)  # default to first language in list

# Translate button
ttk.Button(root, text="Translate", command=translate_text).pack(pady=10)

# Output label and readonly text box
ttk.Label(root, text="Translated text:").pack(pady=(10, 0))
txt_output = tk.Text(root, height=8, wrap=tk.WORD, state=tk.DISABLED)
txt_output.pack(fill=tk.BOTH, padx=10, pady=5)

root.mainloop()