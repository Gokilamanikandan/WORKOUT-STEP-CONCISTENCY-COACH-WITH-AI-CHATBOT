def calculate_metrics(df, step_goal=50000, workout_goal=4):
    total_steps = int(df["steps"].sum())
    total_days = int(df["workout_days"].sum())
    total_minutes = int(df["workout_minutes"].sum())
    weeks = len(df)
    return {
        "total_steps": total_steps,
        "average_weekly_steps": total_steps / weeks if weeks else 0,
        "average_daily_steps": total_steps / (weeks * 7) if weeks else 0,
        "total_workout_days": total_days,
        "total_workout_minutes": total_minutes,
        "average_workout_days": total_days / weeks if weeks else 0,
        "average_workout_minutes": total_minutes / weeks if weeks else 0,
        "step_goal_weeks": int((df["steps"] >= step_goal).sum()),
        "workout_goal_weeks": int((df["workout_days"] >= workout_goal).sum()),
        "weeks_tracked": weeks,
    }

def build_weekly_summary(df):
    rows = []
    for _, row in df.iterrows():
        rows.append({
            "week": row["week"],
            "steps": int(row["steps"]),
            "workout_days": int(row["workout_days"]),
            "workout_minutes": int(row["workout_minutes"]),
        })
    return rows
