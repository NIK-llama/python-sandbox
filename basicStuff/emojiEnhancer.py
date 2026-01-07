emoji_map = {
    "love": "💓",
    "happy": "😃",
    "code": "🧑‍💻",
    "tea": "☕",
    "music": "🎶",
    "food": "😋"
}

user_message = input("Enter your message: ")
updated_words = []
for word in user_message.split():
    clean_input = word.lower().strip(".,!?")
    emoji = emoji_map.get(clean_input)
    if emoji:
        updated_words.append(f"{word} {emoji}")
    else:
        updated_words.append(word)

final_message = " ".join(updated_words)
print("\n Enhanced Message: \n")
print(final_message)