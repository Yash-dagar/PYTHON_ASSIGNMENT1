# Name: YASH DAGAR
# Date: 13 Nov 2025
# Project: Daily Calorie Tracker (Modular Version)

from datetime import datetime

def collect_meals():
    meals = []
    calories = []
    n = int(input("How many meals do you want to log? "))
    for i in range(n):
        meal = input(f"Enter name for meal {i+1}: ")
        cal = float(input(f"Enter calories for {meal}: "))
        meals.append(meal)
        calories.append(cal)
    return meals, calories


def display_report(meals, calories, limit):
    total = sum(calories)
    avg = total / len(calories)

    print("\nMeal Name\tCalories")
    print("--------------------------------")
    for m, c in zip(meals, calories):
        print(f"{m}\t\t{c}")
    print("--------------------------------")
    print(f"Total:\t\t{total}")
    print(f"Average:\t{avg:.2f}")

    if total > limit:
        print("\n⚠ You exceeded your calorie limit!")
    else:
        print("\n✅ You’re within your calorie limit.")

    return total, avg


def save_log(meals, calories, total, avg, limit):
    save = input("\nDo you want to save this report? (yes/no): ").strip().lower()
    if save == "yes":
        with open("calorie_log.txt", "w", encoding="utf-8") as f:
            f.write(f"Session Date: {datetime.now()}\n\n")
            f.write("Meal\tCalories\n")
            f.write("--------------------------\n")
            for m, c in zip(meals, calories):
                f.write(f"{m}\t{c}\n")
            f.write("--------------------------\n")
            f.write(f"Total: {total}\nAverage: {avg:.2f}\n")
            status = "Exceeded" if total > limit else "Within"
            f.write(f"Status: {status} Limit\n")
        print("💾 Session saved successfully as calorie_log.txt")


def main():
    print("🥗 Welcome to the Daily Calorie Tracker 🥗")
    print("Track meals, calculate total calories, and stay healthy!\n")

    meals, calories = collect_meals()
    limit = float(input("\nEnter your daily calorie limit"))