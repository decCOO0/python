import json



# Task 1: Read the entire file

print("--- Task 1 ---")
print("Cybersecurity Login Records:")

# Using 'with' automatically closes the file after reading, even if an error happens.
with open("records.txt", "r", encoding="utf-8") as file:
    content = file.read().rstrip()
    print(content)


# Task 2: Read line by line

print("\n--- Task 2 ---")
with open("records.txt", "r", encoding="utf-8") as file:
    line_number = 1
    for line in file:
        print(f"{line_number}. {line.strip()}")
        line_number += 1

print("Reading line by line is useful for large files because it loads only one line into memory at a time.")


# Task 3: Keep data after closing the file

print("\n--- Task 3 ---")
with open("records.txt", "r", encoding="utf-8") as file:
    lines = file.readlines()

records = []
for line in lines:
    cleaned = line.strip()
    if cleaned == "":
        continue
    parts = cleaned.split(";")
    record = {
        "name": parts[0].strip(),
        "category": parts[1].strip(),
        "status": parts[2].strip(),
        "value": float(parts[3].strip()),
        "code": parts[4].strip()
    }
    records.append(record)

print(records)


# Task 4: Search the file contents

print("\n--- Task 4 ---")
search_term = input("Enter a name or category to search: ").strip().lower()

if search_term == "":
    print("Search term cannot be empty.")
else:
    found = False
    with open("records.txt", "r", encoding="utf-8") as file:
        for line in file:
            cleaned_line = line.strip()
            if cleaned_line != "" and search_term in cleaned_line.lower():
                print(cleaned_line)
                found = True
    if not found:
        print("No matching records")


# Task 5: Write a summary file

print("\n--- Task 5 ---")
values = []
for rec in records:
    values.append(rec["value"])

count = len(values)
total_value = sum(values)
min_value = min(values)
max_value = max(values)

with open("summary.txt", "w", encoding="utf-8") as file:
    file.write("Cybersecurity Login Events Summary\n")
    file.write(f"Number of records: {count}\n")
    file.write(f"Total response time: {total_value} ms\n")
    file.write(f"Smallest response time: {min_value} ms\n")
    file.write(f"Largest response time: {max_value} ms\n")

print("Summary written to summary.txt")


# Task 6: Append a new record

print("\n--- Task 6 ---")
new_name = input("Enter username: ").strip()
new_category = input("Enter category (web/mobile): ").strip()
new_status = input("Enter status (success/failed): ").strip()
new_value = input("Enter response time (ms): ").strip()
new_code = input("Enter event code: ").strip()

new_line = f"{new_name}; {new_category}; {new_status}; {new_value}; {new_code}\n"

with open("records.txt", "a", encoding="utf-8") as file:
    file.write(new_line)

print("Updated records.txt:")
with open("records.txt", "r", encoding="utf-8") as file:
    print(file.read().rstrip())

# If mode "w" were used instead of "a", it would erase all existing records in records.txt.

# Task 7: Handle invalid numeric input

print("\n--- Task 7 ---")
cancelled = False
while True:
    user_input = input("Enter response time in ms (or 'q' to cancel): ").strip().lower()
    if user_input == "q":
        print("Cancelled. No record was added.")
        cancelled = True
        break
    try:
        num_value = float(user_input)
        if num_value < 0:
            print("Value cannot be negative. Please try again.")
        else:
            break
    except ValueError:
        print("Invalid number. Please enter digits only.")

if not cancelled:
    t7_name = input("Enter username: ").strip()
    t7_category = input("Enter category (web/mobile): ").strip()
    t7_status = input("Enter status (success/failed): ").strip()
    t7_code = input("Enter event code: ").strip()
    with open("records.txt", "a", encoding="utf-8") as file:
        file.write(f"{t7_name}; {t7_category}; {t7_status}; {num_value}; {t7_code}\n")
    print("New validated record appended to records.txt.")



# Task 8: Handle division by zero

print("\n--- Task 8 ---")
def calculate_average(total, count):
    """Calculate average response time and handle division by zero."""
    try:
        avg = total / count
    except ZeroDivisionError:
        print("Cannot calculate an average with zero records")
        return None
    else:
        return avg

print("Positive count:", calculate_average(total_value, count))
print("Zero count:", calculate_average(total_value, 0))



# Task 9: Process multiple files safely

print("\n--- Task 9 ---")
def show_file_summary(filename):
    """Read a file safely and display nonempty line count and word count."""
    try:
        with open(filename, "r", encoding="utf-8") as file:
            text = file.read()
    except FileNotFoundError:
        print(f"File not found: {filename}")
    else:
        nonempty_lines = 0
        for line in text.splitlines():
            if line.strip() != "":
                nonempty_lines += 1
        word_count = len(text.split())
        print(f"{filename} -> Nonempty lines: {nonempty_lines}, Words: {word_count}")

show_file_summary("records.txt")
show_file_summary("alerts.txt")
show_file_summary("missing_file.txt")



# Task 10: Save and restore JSON data

print("\n--- Task 10 ---")
# Saving data to JSON stores it on disk so it remains available after the program stops.
with open("records.json", "w", encoding="utf-8") as file:
    json.dump(records, file, indent=4)

with open("records.json", "r", encoding="utf-8") as file:
    restored_records = json.load(file)

print("Restored records:", restored_records)
print("Number of restored records:", len(restored_records))

restored_total = 0
for rec in restored_records:
    restored_total += rec["value"]
print("Total response time:", restored_total, "ms")



# Task 11: Remember a returning user

print("\n--- Task 11 ---")
try:
    with open("username.json", "r", encoding="utf-8") as file:
        saved_user = json.load(file)
    print(f"Welcome back to Cybersecurity Monitor, {saved_user}!")
except FileNotFoundError:
    while True:
        entered_name = input("Enter your name: ").strip()
        if entered_name != "":
            break
        print("Name cannot be empty.")
    with open("username.json", "w", encoding="utf-8") as file:
        json.dump(entered_name, file)
    print(f"Nice to meet you, {entered_name}! Your name has been saved.")



# Task 12: Refactor your program

print("\n--- Task 12 ---")

def load_records(filename="records.json"):
    """Load record dictionaries from a JSON file, or return an empty list if missing."""
    try:
        with open(filename, "r", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        return []


def save_records(data, filename="records.json"):
    """Save a list of record dictionaries to a JSON file."""
    with open(filename, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)


def collect_new_record():
    """Ask the user for a new login record with numeric validation, or return None if cancelled."""
    while True:
        val_input = input("Enter response time in ms (or 'q' to cancel adding a record): ").strip().lower()
        if val_input == "q":
            return None
        try:
            val = float(val_input)
            if val < 0:
                print("Response time cannot be negative.")
            else:
                break
        except ValueError:
            print("Invalid number. Please try again.")

    name = input("Enter username: ").strip()
    category = input("Enter category (web/mobile): ").strip()
    status = input("Enter status (success/failed): ").strip()
    code = input("Enter event code: ").strip()

    return {
        "name": name,
        "category": category,
        "status": status,
        "value": val,
        "code": code
    }


def calculate_summary(data):
    """Calculate count, total, average, min, and max response time for records."""
    if len(data) == 0:
        return None
    nums = [rec["value"] for rec in data]
    total = sum(nums)
    count = len(nums)
    return {
        "count": count,
        "total": total,
        "average": total / count,
        "min": min(nums),
        "max": max(nums)
    }


def display_summary(summary):
    """Print the cybersecurity summary report or a message if there are no records."""
    if summary is None:
        print("No records available")
    else:
        print("Cybersecurity Summary Report:")
        print("Total records:", summary["count"])
        print("Total response time:", summary["total"], "ms")
        print("Average response time:", round(summary["average"], 2), "ms")
        print("Minimum response time:", summary["min"], "ms")
        print("Maximum response time:", summary["max"], "ms")


def main():
    """Run the main refactored cybersecurity logging program."""
    current_records = load_records()
    new_record = collect_new_record()
    if new_record is not None:
        current_records.append(new_record)
        save_records(current_records)
        print("New record saved.")
    summary_info = calculate_summary(current_records)
    display_summary(summary_info)


main()