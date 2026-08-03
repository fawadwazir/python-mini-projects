file = open("filename.txt", "mode")

# "w" mode - creates file or overwrites existing
file = open("myfile.txt", "w")
file.write("Hello, World!\n")
file.write("This is Python file handling.")
file.close()

# read entire file
file = open("myfile.txt", "r")
content = file.read()
print(content)
file.close()

# read line by line
file = open("myfile.txt", "r")
for line in file:
    print(line.strip())
file.close()

# read all lines into a list
file = open("myfile.txt", "r")
lines = file.readlines()
print(lines)
file.close()

# "a" mode - adds to end, never overwrites
file = open("myfile.txt", "a")
file.write("\nThis line is appended.")
file.close()
import os

if os.path.exists("myfile.txt"):
    print("File exists!")
else:
    print("File not found.")

#Mini Project: Note Taking App

import os
from datetime import datetime

NOTES_FILE = "notes.txt"

# ── Menu ──────────────────────────────────────────
def show_menu():
    print("\n====== Note Taking App ======")
    print("1. Add a note")
    print("2. View all notes")
    print("3. Search a note")
    print("4. Delete a note")
    print("5. Clear all notes")
    print("6. Exit")

# ── Add Note ──────────────────────────────────────
def add_note():
    note = input("Enter your note: ").strip()
    if note:
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with open(NOTES_FILE, "a") as file:
            file.write(f"[{timestamp}] {note}\n")
        print("✅ Note saved successfully.")
    else:
        print("❌ Note cannot be empty.")

# ── View All Notes ─────────────────────────────────
def view_notes():
    if not os.path.exists(NOTES_FILE):
        print("📭 No notes found.")
        return
    with open(NOTES_FILE, "r") as file:
        lines = file.readlines()
    if not lines:
        print("📭 No notes found.")
    else:
        print("\n📒 Your Notes:")
        for i, line in enumerate(lines, start=1):
            print(f"{i}. {line.strip()}")

# ── Search Note ────────────────────────────────────
def search_note():
    if not os.path.exists(NOTES_FILE):
        print("📭 No notes found.")
        return
    keyword = input("Enter keyword to search: ").strip().lower()
    with open(NOTES_FILE, "r") as file:
        lines = file.readlines()
    results = [line for line in lines if keyword in line.lower()]
    if results:
        print(f"\n🔍 Found {len(results)} result(s):")
        for i, line in enumerate(results, start=1):
            print(f"{i}. {line.strip()}")
    else:
        print("❌ No matching notes found.")

# ── Delete a Note ──────────────────────────────────
def delete_note():
    view_notes()
    if not os.path.exists(NOTES_FILE):
        return
    with open(NOTES_FILE, "r") as file:
        lines = file.readlines()
    if not lines:
        return
    try:
        choice = int(input("Enter note number to delete: "))
        if 1 <= choice <= len(lines):
            removed = lines.pop(choice - 1)
            with open(NOTES_FILE, "w") as file:
                file.writelines(lines)
            print(f"🗑️ Deleted: {removed.strip()}")
        else:
            print("❌ Invalid note number.")
    except ValueError:
        print("❌ Please enter a valid number.")

# ── Clear All Notes ────────────────────────────────
def clear_notes():
    confirm = input("Are you sure you want to clear all notes? (yes/no): ").strip().lower()
    if confirm == "yes":
        with open(NOTES_FILE, "w") as file:
            file.write("")
        print("🗑️ All notes cleared.")
    else:
        print("❌ Cancelled.")

# ── Main ───────────────────────────────────────────
def main():
    while True:
        show_menu()
        choice = input("Choose an option (1-6): ").strip()

        if choice == "1":
            add_note()
        elif choice == "2":
            view_notes()
        elif choice == "3":
            search_note()
        elif choice == "4":
            delete_note()
        elif choice == "5":
            clear_notes()
        elif choice == "6":
            print("👋 Goodbye!")
            break
        else:
            print("❌ Invalid choice. Please select 1-6.")

if __name__ == "__main__":
    main()