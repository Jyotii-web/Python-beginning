filename = "student_notes.txt"

while True:
    print("\n1. Write Notes")
    print("2. Read Notes")
    print("3. Add More Notes")
    print("4. Exit")

    choice = input("Choose: ")

    if choice == "1":
        text = input("Enter notes: ")

        with open(filename, "w") as file:
            file.write(text + "\n")

        print("Notes saved!")

    elif choice == "2":
        try:
            with open(filename, "r") as file:
                print(file.read())
        except FileNotFoundError:
            print("No notes found.")

    elif choice == "3":
        text = input("Enter additional notes: ")

        with open(filename, "a") as file:
            file.write(text + "\n")

        print("Notes added!")

    elif choice == "4":
        break

    else:
        print("Invalid choice")