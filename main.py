FILE_NAME = "notes.txt"

while True:
    print("\n===== FILE HANDLING MENU =====")
    print("1. Write to File")
    print("2. Read File")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        text = input("Enter text: ")
        with open(FILE_NAME, "a") as file:
            file.write(text + "\n")
        print("✅ Data saved successfully.")

    elif choice == "2":
        try:
            with open(FILE_NAME, "r") as file:
                content = file.read()

            if content:
                print("\n----- File Content -----")
                print(content)
            else:
                print("File is empty.")

        except FileNotFoundError:
            print("File not found.")

    elif choice == "3":
        print("👋 Thank you!")
        break

    else:
        print("❌ Invalid choice.")