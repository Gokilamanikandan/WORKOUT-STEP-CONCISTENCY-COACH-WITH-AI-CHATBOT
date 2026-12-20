import plotly.express as px
import plotly.graph_objects as go

def create_step_chart(df, step_goal):
    fig = px.line(df, x="week", y="steps", markers=True,
                  title="Weekly steps", labels={"week": "Week", "steps": "Steps"})
    fig.add_hline(y=step_goal, line_dash="dash", annotation_text=f"Goal: {step_goal:,}")
    fig.update_layout(margin=dict(l=10, r=10, t=50, b=10), xaxis_title="Week", yaxis_title="Steps")
    return fig

def create_workout_chart(df, workout_goal):
    fig = go.Figure()
    fig.add_trace(go.Bar(x=df["week"], y=df["workout_days"], name="Workout days"))
    fig.add_hline(y=workout_goal, line_dash="dash", annotation_text=f"Goal: {workout_goal} days")
    fig.update_layout(title="Workout days per week", xaxis_title="Week",
                      yaxis_title="Workout days", yaxis=dict(range=[0, 7]),
                      margin=dict(l=10, r=10, t=50, b=10))
    return fig
