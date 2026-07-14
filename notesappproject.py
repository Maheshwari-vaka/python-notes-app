notes = []

while True:
    print("\n===== Notes App =====")
    print("1. Add Note")
    print("2. View Notes")
    print("3. Delete Note")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        note = input("Enter note: ")
        notes.append(note)
        print("Note added successfully!")

    elif choice == "2":
        if len(notes) == 0:
            print("No notes available.")
        else:
            print("\nYour Notes:")
            for i, note in enumerate(notes, start=1):
                print(f"{i}. {note}")

    elif choice == "3":
        if len(notes) == 0:
            print("No notes to delete.")
        else:
            for i, note in enumerate(notes, start=1):
                print(f"{i}. {note}")

            num = int(input("Enter note number to delete: "))

            if 1 <= num <= len(notes):
                deleted = notes.pop(num - 1)
                print(f"Deleted: {deleted}")
            else:
                print("Invalid note number!")

    elif choice == "4":
        print("Exiting Notes App...")
        break

    else:
        print("Invalid choice!")
