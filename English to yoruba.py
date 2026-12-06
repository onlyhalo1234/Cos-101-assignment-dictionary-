words = {
    "Apple": "Apùù",
    "Window": "Ferese",
    "Garden": "Ọgbà",
    "Money": "Owó",
    "School": "Ilé-ẹ̀kọ́",
    "Freedom": "Òmìnira",
    "River": "Odò",
    "Family": "Ìdílé",
    "Journey": "Ìrìnàjò",
    "Market": "Ọjà",
    "Dream": "Àlá",
    "Chair": "Àga",
    "Bottle": "Ìgò",
    "Shadow": "Òjìji",
    "Morning": "Òwúrọ̀",
    "Friend": "Ọ̀rẹ́",
    "Courage": "Ìgboyà",
    "Village": "Abúlé",
    "Candle": "Fìtílà",
    "Happiness": "Ayọ̀"
}

# Translation function
def translate():
    word = entry.get().strip().title()

    if word in words:
        result.config(text=words[word])
    else:
        result.config(text="Word not found!")

# Create window
window = tk.Tk()
window.title("English to Yoruba Translator")
window.geometry("400x350")
window.config(bg="lightblue")

# Heading
tk.Label(
    window,
    text="ENGLISH TO YORUBA",
    font=("Arial", 18, "bold"),
    bg="lightblue"
).pack(pady=20)

# Entry label
tk.Label(
    window,
    text="Enter English Word:",
    bg="lightblue"
).pack()

# Entry box
entry = tk.Entry(window, font=("Arial", 14))
entry.pack(pady=10)

# Language dropdown
language = tk.StringVar()
language.set("Yoruba")

dropdown = tk.OptionMenu(
    window, language, "Yoruba"
)
dropdown.pack(pady=10)

# Translate button
tk.Button(
    window,
    text="TRANSLATE",
    command=translate,
    bg="green",
    fg="white",
    font=("Arial", 12, "bold")
).pack(pady=15)

# Result label
tk.Label(
    window,
    text="Yoruba Translation:",
    bg="lightblue",
    font=("Arial", 12)
).pack()

result = tk.Label(
    window,
    text="",
    font=("Arial", 16, "bold"),
    bg="white",
    width=25,
    height=2
)
result.pack(pady=10)

# Run application
window.mainloop()
