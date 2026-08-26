"""
Day 16: File Writing in Python
Mini-project: Daily Journal Logger
Topics Covered:
1. Writing files (w mode)
2. Appending files (a mode)
3. Writing multiple lines
4. Writing lists to files
5. Handling file writing errors
"""

import os
from datetime import datetime

JOURNAL_FILE = "journal.txt"

# ── Menu ──────────────────────────────────────────
def show_menu():
    print("\n====== Daily Journal Logger ======")
    print("1. Write new entry")
    print("2. View all entries")
    print("3. Search entries by keyword")
    print("4. Delete last entry")
    print("5. Clear all entries")
    print("6. Export journal to new file")
    print("7. Exit")

# ── Write New Entry ────────────────────────────────
def write_entry():
    print("\n📝 Write your journal entry (press Enter twice when done):")
    lines = []
    while True:
        line = input()
        if line == "":
            break
        lines.append(line)

    if not lines:
        print("❌ Entry cannot be empty.")
        return

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    entry = f"\n{'='*45}\n"
    entry += f"📅 Date & Time: {timestamp}\n"
    entry += f"{'='*45}\n"
    entry += "\n".join(lines)
    entry += "\n"

    try:
        with open(JOURNAL_FILE, "a") as file:
            file.write(entry)
        print("✅ Journal entry saved successfully!")
    except Exception as e:
        print(f"❌ Error saving entry: {e}")

# ── View All Entries ───────────────────────────────
def view_entries():
    if not os.path.exists(JOURNAL_FILE):
        print("📭 No journal entries found.")
        return
    try:
        with open(JOURNAL_FILE, "r") as file:
            content = file.read()
        if not content.strip():
            print("📭 Journal is empty.")
        else:
            print("\n📖 Your Journal Entries:")
            print(content)
    except Exception as e:
        print(f"❌ Error reading journal: {e}")

# ── Search Entries ─────────────────────────────────
def search_entries():
    if not os.path.exists(JOURNAL_FILE):
        print("📭 No journal entries found.")
        return
    keyword = input("🔍 Enter keyword to search: ").strip().lower()
    if not keyword:
        print("❌ Keyword cannot be empty.")
        return
    try:
        with open(JOURNAL_FILE, "r") as file:
            content = file.read()

        # Split into individual entries
        entries = content.split("=" * 45)
        matches = []
        for i in range(len(entries)):
            if keyword in entries[i].lower():
                matches.append(entries[i])

        if matches:
            print(f"\n🔍 Found {len(matches)} matching entry/entries:\n")
            for match in matches:
                if match.strip():
                    print("=" * 45)
                    print(match.strip())
        else:
            print(f"❌ No entries found with keyword '{keyword}'.")
    except Exception as e:
        print(f"❌ Error searching journal: {e}")

# ── Delete Last Entry ──────────────────────────────
def delete_last_entry():
    if not os.path.exists(JOURNAL_FILE):
        print("📭 No journal entries found.")
        return
    try:
        with open(JOURNAL_FILE, "r") as file:
            content = file.read()

        entries = content.strip().split("=" * 45)
        entries = [e for e in entries if e.strip()]

        if not entries:
            print("📭 No entries to delete.")
            return

        print("\n🗑️ Last entry to be deleted:")
        print("=" * 45)
        print(entries[-1].strip())

        confirm = input("\nAre you sure you want to delete it? (yes/no): ").strip().lower()
        if confirm == "yes":
            entries = entries[:-1]
            new_content = ""
            for entry in entries:
                new_content += "=" * 45 + entry

            with open(JOURNAL_FILE, "w") as file:
                file.write(new_content)
            print("✅ Last entry deleted successfully!")
        else:
            print("❌ Deletion cancelled.")
    except Exception as e:
        print(f"❌ Error deleting entry: {e}")

# ── Clear All Entries ──────────────────────────────
def clear_journal():
    if not os.path.exists(JOURNAL_FILE):
        print("📭 No journal entries found.")
        return
    confirm = input("⚠️ Are you sure you want to clear ALL entries? (yes/no): ").strip().lower()
    if confirm == "yes":
        try:
            with open(JOURNAL_FILE, "w") as file:
                file.write("")
            print("🗑️ All journal entries cleared.")
        except Exception as e:
            print(f"❌ Error clearing journal: {e}")
    else:
        print("❌ Cancelled.")

# ── Export Journal ─────────────────────────────────
def export_journal():
    if not os.path.exists(JOURNAL_FILE):
        print("📭 No journal entries found.")
        return
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    export_file = f"journal_export_{timestamp}.txt"
    try:
        with open(JOURNAL_FILE, "r") as file:
            content = file.read()
        with open(export_file, "w") as file:
            file.write(f"Journal Export — {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            file.write("=" * 45 + "\n")
            file.write(content)
        print(f"✅ Journal exported successfully to '{export_file}'!")
    except Exception as e:
        print(f"❌ Error exporting journal: {e}")

# ── Main ───────────────────────────────────────────
def main():
    print("Welcome to your Daily Journal Logger! 📔")
    while True:
        show_menu()
        choice = input("\nChoose an option (1-7): ").strip()

        if choice == "1":
            write_entry()
        elif choice == "2":
            view_entries()
        elif choice == "3":
            search_entries()
        elif choice == "4":
            delete_last_entry()
        elif choice == "5":
            clear_journal()
        elif choice == "6":
            export_journal()
        elif choice == "7":
            print("👋 Goodbye! Keep journaling! 📔")
            break
        else:
            print("❌ Invalid choice. Please select 1-7.")

if __name__ == "__main__":
    main()