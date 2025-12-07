import marimo as mo
import matplotlib.pyplot as plt
import numpy as np

# Email: 24f2008463@ds.study.iitm.ac.in

app = mo.App()

@app.cell
def __():
    import marimo as mo
    import matplotlib.pyplot as plt
    import numpy as np
    return mo, np, plt

@app.cell
def __(mo):
    mo.md("# Interactive Data Analysis")
    return

@app.cell
def __(mo):
    # Slider to control the number of data points
    points_slider = mo.ui.slider(start=10, stop=1000, step=10, value=100, label="Number of Points")
    points_slider
    return points_slider,

@app.cell
def __(np, points_slider):
    # Retrieve the value from the slider
    # This cell depends on 'points_slider', so it re-runs when the slider changes
    num_points = points_slider.value
    
    # Generate random data based on the slider value
    x = np.random.rand(num_points)
    y = x * 2 + np.random.normal(0, 0.2, num_points)
    return num_points, x, y

@app.cell
def __(mo, num_points):
    # Dynamic markdown output showing the current count
    mo.md(f"**Current number of points:** {num_points}")
    return

@app.cell
def __(plt, x, y):
    # Plotting the data
    # This cell depends on 'x' and 'y', which change when the slider changes
    fig, ax = plt.subplots()
    ax.scatter(x, y, alpha=0.5)
    ax.set_title("Scatter Plot of Random Data")
    ax.set_xlabel("X Variable")
    ax.set_ylabel("Y Variable")
    
    # Display the plot
    plt.gca()
    return ax, fig

if __name__ == "__main__":
    app.run()
