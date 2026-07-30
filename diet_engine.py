def generate_daily_diet(is_veg, goal):
    if is_veg:
        if goal == "muscle_gain":
            return [
                "Breakfast: Oats with milk and nuts",
                "Lunch: Brown rice, dal, paneer",
                "Snack: Banana + peanut butter",
                "Dinner: Chapati, mixed vegetables, curd"
            ]
        elif goal == "weight_loss":
            return [
                "Breakfast: Fruits and sprouts",
                "Lunch: Chapati, dal, salad",
                "Snack: Apple or nuts",
                "Dinner: Vegetable soup"
            ]
        else:
            return [
                "Breakfast: Idli / oats",
                "Lunch: Rice, dal, vegetables",
                "Dinner: Chapati, sabzi, curd"
            ]
    else:
        if goal == "muscle_gain":
            return [
                "Breakfast: Eggs and oats",
                "Lunch: Chicken breast, rice",
                "Snack: Boiled eggs",
                "Dinner: Fish or chicken, vegetables"
            ]
        elif goal == "weight_loss":
            return [
                "Breakfast: Boiled eggs",
                "Lunch: Grilled chicken salad",
                "Snack: Fruits",
                "Dinner: Soup and vegetables"
            ]
        else:
            return [
                "Breakfast: Eggs",
                "Lunch: Fish or chicken with rice",
                "Dinner: Chapati and vegetables"
            ]


def generate_weekly_diet(is_veg, goal):
    week = {}
    days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]

    for day in days:
        week[day] = generate_daily_diet(is_veg, goal)

    return week
