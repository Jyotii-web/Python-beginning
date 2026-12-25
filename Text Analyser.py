text = input("Enter a paragraph: ")

words = text.lower().split()
word_frequency = {}

for word in words:
    word = word.strip(".,!?;:")
    if word:
        word_frequency[word] = word_frequency.get(word, 0) + 1

print("Total words:", len(words))
print("Unique words:", len(word_frequency))

print("\nWord Frequency:")

for word, count in sorted(
    word_frequency.items(),
    key=lambda item: item[1],
    reverse=True
):
    print(word, ":", count)