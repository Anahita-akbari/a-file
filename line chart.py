import plotly.express as px
import pandas as pd

data = {
    "Day": ["Monday", "Tuesday", "Wednesday", "Thursday",
            "Friday", "Saturday", "Sunday"],

    "Temperature": [18, 21, 19, 24, 22, 20, 23],
    "Humidity": [8, 15, 29, 21, 2, 0, 11]
}

df = pd.DataFrame(data)
fig = px.line(
    data_frame=df,
    x='Day',
    y='Temperature',
    title="Weekly Temperature",
    color_discrete_sequence=["#9370DB"]
)
fig.update_traces(
    name="Temperature",
    showlegend=True,
    line=dict(color="#9370DB", width=5)
)
fig.add_scatter(
    x=df["Day"],
    y=df["Humidity"],
    mode="lines",
    name="Humidity",
    line=dict(color="#4169E1", width=5)
)
fig.show()
