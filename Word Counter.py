text = input("Enter a paragraph: ")

words = text.split()

print("Total words:", len(words))
print("Total characters:", len(text))
print("Total letters:", sum(ch.isalpha() for ch in text))
print("Total digits:", sum(ch.isdigit() for ch in text))