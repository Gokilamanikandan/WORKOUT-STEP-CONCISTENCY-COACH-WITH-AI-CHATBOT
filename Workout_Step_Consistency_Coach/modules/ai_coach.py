import os
from dotenv import load_dotenv

load_dotenv()

def _local_grounded_response(question, df, metrics, step_goal, workout_goal):
    first = df.iloc[0]
    last = df.iloc[-1]
    step_change = int(last["steps"] - first["steps"])
    direction = "increased" if step_change > 0 else "decreased" if step_change < 0 else "stayed the same"
    step_rate = metrics["step_goal_weeks"] / max(metrics["weeks_tracked"], 1) * 100
    workout_rate = metrics["workout_goal_weeks"] / max(metrics["weeks_tracked"], 1) * 100

    return f"""### Your consistency check

Across **{metrics['weeks_tracked']} weeks**, you recorded **{metrics['total_steps']:,} total steps** and **{metrics['total_workout_days']} workout days**.

- Average weekly steps: **{metrics['average_weekly_steps']:,.0f}**
- Average daily steps (weekly total divided by 7): **{metrics['average_daily_steps']:,.0f}**
- Average workout days per week: **{metrics['average_workout_days']:.1f}**
- Average workout minutes per week: **{metrics['average_workout_minutes']:.0f}**
- You met your step goal of {step_goal:,} in **{metrics['step_goal_weeks']} of {metrics['weeks_tracked']} weeks** ({step_rate:.0f}%).
- You met your workout goal of {workout_goal} days in **{metrics['workout_goal_weeks']} of {metrics['weeks_tracked']} weeks** ({workout_rate:.0f}%).

Your steps {direction} by **{abs(step_change):,}** from {first['week']} to {last['week']}.

### A realistic next step

For next week, aim for around **{max(1, int(metrics['average_weekly_steps'] * 1.05)):,} steps** (about 5% above your current weekly average) and **{min(7, max(1, round(metrics['average_workout_days'])))} workout days**. If that feels too demanding, repeat your latest comfortable week instead.

**Encouragement:** Consistency is built through repeatable habits. A steady, manageable target is more useful than trying to make a huge jump all at once.

*This is a data-based general activity summary, not medical advice.*"""

def generate_coach_response(question, df, metrics, weekly_summary, step_goal, workout_goal, chat_history=None):
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        return _local_grounded_response(question, df, metrics, step_goal, workout_goal) + "\n\n*Note: Gemini API key is not configured, so this response was generated using the app's built-in data analysis.*"

    try:
        from google import genai
        client = genai.Client(api_key=api_key)
        context = (
            f"User question: {question}\n"
            f"Weekly records: {weekly_summary}\n"
            f"Calculated metrics: {metrics}\n"
            f"Weekly step goal: {step_goal}; workout days goal: {workout_goal}\n"
        )
        history_text = ""
        for item in (chat_history or [])[-8:]:
            history_text += f"\n{item['role']}: {item['content']}"
        prompt = f"""You are a supportive, cautious fitness-log consistency coach.
Use ONLY the supplied records and calculated metrics for claims about this user.
Do not invent measurements, diagnoses, calories, or missing data. Be encouraging,
specific, concise, and practical. Give realistic next-week adjustments. If asked
something the data cannot answer, say what information is missing. Avoid medical
claims and remind the user to adapt activity to their ability.

{context}
Recent conversation:{history_text}

Answer the user's latest question with a data-grounded summary and practical next step."""
        response = client.models.generate_content(
            model="gemini-3.5-flash",
            contents=prompt,
        )
        if response.text:
            return response.text
        return _local_grounded_response(question, df, metrics, step_goal, workout_goal)
    except Exception as exc:
        return (_local_grounded_response(question, df, metrics, step_goal, workout_goal)
                + f"\n\n*Gemini was unavailable ({type(exc).__name__}); showing the built-in data-based response instead.*")
