def get_health_data():
    print("Welcome to your Health Assistant!")
    age = int(input("Enter your age: "))
    weight = float(input("Enter your weight (kg): "))
    height = float(input("Enter your height (cm): "))
    sleep_hours = float(input("Average sleep hours per night: "))
    exercise_days = int(input("How many days per week do you exercise? "))
    diet = input("Describe your diet (e.g., balanced, high-fat, vegetarian): ").lower()
    return {
        "age": age,
        "weight": weight,
        "height": height,
        "sleep_hours": sleep_hours,
        "exercise_days": exercise_days,
        "diet": diet
    }

def suggest_habits(data):
    suggestions = []
    bmi = data["weight"] / ((data["height"]/100) ** 2)
    if bmi < 18.5:
        suggestions.append("Consider increasing calorie intake for healthy weight gain.")
    elif bmi > 25:
        suggestions.append("Try to include more physical activity and monitor your calorie intake.")
    else:
        suggestions.append("Your weight is in a healthy range. Keep it up!")

    if data["sleep_hours"] < 7:
        suggestions.append("Aim for at least 7-8 hours of sleep per night for optimal health.")
    else:
        suggestions.append("Great job maintaining healthy sleep habits!")

    if data["exercise_days"] < 3:
        suggestions.append("Try to exercise at least 3 times a week.")
    else:
        suggestions.append("Good job staying active!")

    if "high-fat" in data["diet"]:
        suggestions.append("Consider reducing saturated fat and increasing fruits and vegetables.")
    elif "vegetarian" in data["diet"]:
        suggestions.append("Ensure you get enough protein and vitamin B12.")
    elif "balanced" in data["diet"]:
        suggestions.append("Keep maintaining a balanced diet!")

    return suggestions

def main():
    data = get_health_data()
    print("\nHere are some suggestions for better habits:")
    for s in suggest_habits(data):
        print("- " + s)

if __name__ == "__main__":
    main()