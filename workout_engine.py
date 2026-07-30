def generate_daily_workout(level, goal):
    if level == "beginner":
        if goal == "muscle_gain":
            return [
                "Warm-up: 5 min stretching",
                "Bodyweight squats – 3x12",
                "Push-ups – 3x8",
                "Plank – 3x20 sec",
                "Cool-down stretching"
            ]
        elif goal == "weight_loss":
            return [
                "Jumping jacks – 3x30 sec",
                "Squats – 3x15",
                "Mountain climbers – 3x20",
                "Plank – 3x20 sec"
            ]
        else:
            return [
                "Walking – 15 min",
                "Light squats – 3x10",
                "Stretching"
            ]

    elif level == "intermediate":
        if goal == "muscle_gain":
            return [
                "Squats – 4x12",
                "Push-ups – 4x15",
                "Lunges – 3x12",
                "Plank – 3x40 sec"
            ]
        elif goal == "weight_loss":
            return [
                "Burpees – 3x15",
                "Jump squats – 3x15",
                "High knees – 3x30 sec"
            ]
        else:
            return [
                "Jogging – 20 min",
                "Bodyweight exercises",
                "Stretching"
            ]

    else:  # advanced
        return [
            "Weighted squats – 4x10",
            "Push-ups – 4x20",
            "Plank – 3x60 sec",
            "HIIT – 10 min"
        ]


def generate_weekly_workout(level, goal):
    days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    plan = {}

    for day in days:
        if day == "Sunday":
            plan[day] = ["Rest / Active recovery"]
        else:
            plan[day] = generate_daily_workout(level, goal)

    return plan
