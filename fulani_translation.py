import tkinter as tk
from tkinter import ttk, messagebox

# Fulani translations
translations = {
    "apple": "Appel",
    "window": "Fenetre",
    "garden": "Ngesa",
    "money": "Kaalisi",
    "school": "Janngirde",
    "freedom": "Ndimaagu",
    "river": "Maayo",
    "family": "Galle",
    "journey": "Yahdu",
    "market": "Luumo",
    "dream": "Jiytol",
    "chair": "Kursi",
    "bottle": "Luuluwal",
    "shadow": "Cukkol",
    "morning": "Subaka",
    "friend": "Haburu",
    "courage": "Muñal",
    "village": "Wuro",
    "candle": "Fitila",
    "happiness": "Weltaare"
}

# Translation function
def translate():
    word = word_entry.get().strip().lower()

    if not word:
        messagebox.showwarning("Warning", "Please enter a word")
        return

    result = translations.get(word)

    if result:
        result_label.config(text=result)
    else:
        result_label.config(text="Word not found!")

# Create window
root = tk.Tk()
root.title("NAIJA TRANSLATION")
root.geometry("500x400")
root.resizable(False, False)

# Heading
heading = tk.Label(
    root,
    text="NAIJA TRANSLATION",
    font=("Arial", 22, "bold")
)
heading.pack(pady=25)

# Language selection
language_box = ttk.Combobox(
    root,
    values=["Fulani"],
    state="readonly",
    font=("Arial", 12),
    width=25
)
language_box.set("Select Language")
language_box.pack(pady=15)

# Word input
word_entry = tk.Entry(
    root,
    font=("Arial", 14),
    width=25
)
word_entry.pack(pady=15)

# Translation result
result_label = tk.Label(
    root,
    text="Translated word appears here",
    font=("Arial", 14),
    fg="blue"
)
result_label.pack(pady=20)

# Translate button
translate_button = tk.Button(
    root,
    text="TRANSLATE",
    font=("Arial", 12, "bold"),
    command=translate,
    bg="lightblue",
    width=15
)
translate_button.pack(pady=15)

# Run application
root.mainloop()