from collections import Counter
import csv
from pathlib import Path

path = Path(__file__).with_name("mistakes.csv")

print("Exam Error Log Tracker")
def add_mistake():
    topic = input("enter the topic:")
    print(topic)
    question = input("enter the question: ")
    print(question)
    print("1. Misunderstanding")
    print("2. Rushing")
    reason = input("choose 1 or 2: ")
    while reason not in ("1", "2"):
        print("invalid choice")
        reason = input("choose 1 or 2: ")

    if reason =="1":
        reason_name = "misunderstanding"
    else:
        reason_name = "rushing"

    print(reason_name)


    with open(path, "a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        if file.tell() == 0:
            writer.writerow(["topic", "question", "reason"])

        writer.writerow([topic, question, reason_name])

    print("mistake saved successfully!")
def show_statistics():
    topic_counts = Counter()
    total = 0 

    with open(path, "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            topic_name = row["topic"].strip().title()
            topic_counts[topic_name] += 1
            total+= 1

    print("Total mistakes:", total)
    for name, count in topic_counts.most_common():
        print(name, "-", count)
def show_mistakes():
    with open(path, "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            print(row["topic"], "-", row["question"], "-",
row["reason"])

while True:
    print("\n===== Main Menu =====")
    print("1. Add a mistake")
    print("2. View all mistakes")
    print("3. View statistics")
    print("4. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        add_mistake()

    elif choice in ("2", "3") and not path.exists():
        print("No mistakes saved yet.")

    elif choice == "2":
        show_mistakes()

    elif choice == "3":
        show_statistics()

    elif choice == "4":
        print("Goodbye!")
        break

    else:
        print("Invalid choice.")