import tkinter as tk
from tkinter import ttk, messagebox

# NAIJA TRANSLATION: English-to-Yoruba word translator

translations = {
    "apple": "apu",
    "window": "ferese",
    "garden": "ogba",
    "money": "owo",
    "school": "ile-iwe",
    "freedom": "ominira",
    "river": "odo",
    "family": "ebi",
    "journey": "irin-ajo",
    "market": "oja",
    "dream": "ala",
    "chair": "aga",
    "bottle": "igo",
    "shadow": "ojiji",
    "morning": "owuro",
    "friend": "ore",
    "courage": "igboya",
    "village": "ilu",
    "candle": "fitila",
    "happiness": "ayo"
}

# Five language options
languages = [
    "English (Bekee)",
    "Yoruba",
    "Igbo",
    "Hausa",
    "Pidgin"
]


def translate_word():
    word = word_entry.get().strip().lower()

    if not word:
        messagebox.showwarning(
            "Ikilo",
            "Jowo te oro kan."
        )
        return

    if language_var.get() != "English (Bekee)":
        result_var.set(
            "A ko tii se itumo ede yii. Yan English."
        )
        return

    result_var.set(
        translations.get(
            word,
            "A ko ri oro yii. Te okan ninu awon oro 20."
        )
    )


# Create main window
root = tk.Tk()

root.title("NAIJA TRANSLATION")
root.geometry("500x380")
root.resizable(False, False)

root.configure(bg="#f2f6ff")


# Heading
tk.Label(
    root,
    text="NAIJA TRANSLATION",
    font=("Arial", 20, "bold"),
    bg="#f2f6ff",
    fg="#172554"
).pack(pady=(22, 18))


# Language selection
tk.Label(
    root,
    text="Yan ede:",
    font=("Arial", 12),
    bg="#f2f6ff",
    fg="#172554"
).pack()


language_var = tk.StringVar(
    value=languages[0]
)

ttk.Combobox(
    root,
    textvariable=language_var,
    values=languages,
    state="readonly",
    font=("Arial", 11),
    width=25
).pack(pady=(6, 16))


# Word input section
tk.Label(
    root,
    text="Te oro:",
    font=("Arial", 12),
    bg="#f2f6ff",
    fg="#172554"
).pack()


word_entry = tk.Entry(
    root,
    font=("Arial", 13),
    width=28,
    justify="center"
)

word_entry.pack(pady=(6, 14))

word_entry.focus()


# Translation output section
tk.Label(
    root,
    text="Oro ti a tumo:",
    font=("Arial", 12),
    bg="#f2f6ff",
    fg="#172554"
).pack()


result_var = tk.StringVar()


tk.Label(
    root,
    textvariable=result_var,
    font=("Arial", 16, "bold"),
    bg="#f2f6ff",
    fg="#0f766e",
    wraplength=420
).pack(pady=(6, 18))


# Translate button
tk.Button(
    root,
    text="Tumo",
    command=translate_word,
    font=("Arial", 12, "bold"),
    bg="#1d4ed8",
    fg="white",
    activebackground="#1e40af",
    activeforeground="white",
    padx=22,
    pady=6,
    cursor="hand2"
).pack()


# Press Enter to translate
root.bind(
    "<Return>",
    lambda event: translate_word()
)


# Run application
root.mainloop()
