print("===== Word Count Tool =====")

text = input("Enter a sentence:\n")

words = text.split()

print("\n===== Result =====")
print(f"Total Words      : {len(words)}")
print(f"Total Characters : {len(text)}")

frequency = {}

for word in words:
    word = word.lower()
    frequency[word] = frequency.get(word, 0) + 1

print("\nWord Frequency:")
for word, count in frequency.items():
    print(f"{word} : {count}")