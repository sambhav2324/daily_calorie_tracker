import datetime
print("\n===============================")
print("     Welcome to Calorie Tracker")
print("===============================\n")
print("This tool helps you log your meals, calculate your total daily calories,")
print("compare it with your daily limit, and optionally save your session.\n")

meals = []
calories = []

num_meals = int(input("How many meals do you want to enter today? "))

for i in range(num_meals):
    meal_name = input(f"\nEnter meal {i+1} name: ").strip().capitalize()
    cal = float(input(f"Enter calories for {meal_name}: "))
    meals.append(meal_name)
    calories.append(cal)

total_calories = sum(calories)
average_calories = total_calories / len(calories)

daily_limit = float(input("\nEnter your daily calorie limit: "))


if total_calories > daily_limit:
    status_message = " You have exceeded your daily calorie limit!"
else:
    status_message = " Great! You are within your daily calorie limit."

print("\n\n========== Daily Summary ==========\n")
print("Meal Name\tCalories")
print("-----------------------------------")

for meal, cal in zip(meals, calories):
    print(f"{meal:<12}\t{cal}")

print("-----------------------------------")
print(f"Total:\t\t{total_calories}")
print(f"Average:\t{average_calories:.2f}")
print(f"Limit:\t\t{daily_limit}")
print("-----------------------------------")
print(status_message)

save_option = input("\nWould you like to save this session to a file? (yes/no): ").lower()

if save_option in ['yes', 'y']:
    filename = "calorie_log.txt"
    with open(filename, "a") as file:
        file.write("\n==============================\n")
        file.write(f"Date: {datetime.datetime.now()}\n")
        file.write("------------------------------\n")
        for meal, cal in zip(meals, calories):
            file.write(f"{meal:<12}\t{cal}\n")
        file.write("------------------------------\n")
        file.write(f"Total:\t\t{total_calories}\n")
        file.write(f"Average:\t{average_calories:.2f}\n")
        file.write(f"Daily Limit:\t{daily_limit}\n")
        file.write(f"Status:\t\t{status_message}\n")
        file.write("==============================\n")
    print(f"\n Session saved successfully in '{filename}'.")
else:
    print("\nSession not saved. Goodbye!")

print("\nThank you for using Daily Calorie Tracker! ")
