import tkinter as tk
from tkinter import ttk, messagebox

# NAIJA TRANSLATION: English-to-Igbo word translator

translations = {
    "apple": "apụl",
    "window": "windo",
    "garden": "ogige",
    "money": "ego",
    "school": "ụlọ akwụkwọ",
    "freedom": "nnwere onwe",
    "river": "osimiri",
    "family": "ezinụlọ",
    "journey": "njem",
    "market": "ahịa",
    "dream": "nrọ",
    "chair": "oche",
    "bottle": "karama",
    "shadow": "onyinyo",
    "morning": "ụtụtụ",
    "friend": "enyi",
    "courage": "obi ike",
    "village": "obodo",
    "candle": "kandụl",
    "happiness": "obi ụtọ"
}

# Five language options
languages = [
    "Bekee (English)",
    "Igbo",
    "Yoruba",
    "Hausa",
    "Fulani"
]


def translate_word():
    word = word_entry.get().strip().lower()

    if not word:
        messagebox.showwarning(
            "Ọ dị mkpa",
            "Biko tinye okwu."
        )
        return

    if language_var.get() != "Bekee (English)":
        result_var.set(
            "Asụsụ a adịghị ugbu a. Họrọ Bekee."
        )
        return

    result_var.set(
        translations.get(
            word,
            "Achọtaghị okwu a. Tinye otu n'ime okwu 20."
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
    text="Họrọ asụsụ:",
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
    text="Tinye okwu:",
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
    text="Okwu a tụgharịrị:",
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
    text="Tụgharịa",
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
