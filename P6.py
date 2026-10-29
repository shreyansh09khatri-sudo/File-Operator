import os
from datetime import datetime

FILE = "journal.txt"

while True:
    print("\nWelcome to Personal Journal Manager!")
    print("1. Add a New Entry")
    print("2. View All Entries")
    print("3. Search for an Entry")
    print("4. Delete All Entries")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        entry = input("Enter your journal entry: ")

        with open(FILE, "a") as f:
            date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            f.write("[" + date + "]\n")
            f.write(entry + "\n\n")

        print("Entry added successfully!")

    elif choice == "2":
        if os.path.exists(FILE):
            with open(FILE, "r") as f:
                data = f.read()

            if data:
                print("\nYour Journal Entries:")
                print(data)
            else:
                print("No journal entries found.")
        else:
            print("Error: The journal file does not exist.")
            print("Please add a new entry first.")

    elif choice == "3":
        keyword = input("Enter a keyword or date to search: ")

        if os.path.exists(FILE):
            with open(FILE, "r") as f:
                data = f.read()

            if keyword.lower() in data.lower():
                print("\nMatching Entries:")
                print(data)
            else:
                print("No entries found for:", keyword)
        else:
            print("Error: The journal file does not exist.")

    elif choice == "4":
        if os.path.exists(FILE):
            confirm = input(
                "Are you sure you want to delete all entries? (yes/no): "
            )

            if confirm.lower() == "yes":
                os.remove(FILE)
                print("All journal entries have been deleted.")
            else:
                print("Deletion cancelled.")
        else:
            print("No journal entries to delete.")

    elif choice == "5":
        print("Thank you for using Personal Journal Manager. Goodbye!")
        break

    else:
        print("Invalid option. Please select a valid option.")