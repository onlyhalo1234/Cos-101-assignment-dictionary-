# HAUSA DICTIONARY PROGRAM

hausa_dictionary = {
    "Apple": "Tuffa",
    "Window": "Taga",
    "Garden": "Lambu",
    "Money": "Kudi",
    "School": "Makaranta",
    "Freedom": "'Yanci",
    "River": "Kogi",
    "Family": "Iyali",
    "Journey": "Tafiya",
    "Market": "Kasuwa",
    "Dream": "Mafarki",
    "Chair": "Kujera",
    "Bottle": "Kwalba",
    "Shadow": "Inuwa",
    "Morning": "Safe",
    "Friend": "Aboki",
    "Courage": "Jarumta",
    "Village": "Kauye",
    "Candle": "Kyandir",
    "Happiness": "Farin ciki"
}

# Display the Hausa Dictionary
print("========== HAUSA DICTIONARY ==========")

for english, hausa in hausa_dictionary.items():
    print(english, ":", hausa)

print("======================================")
print("Total words:", len(hausa_dictionary))