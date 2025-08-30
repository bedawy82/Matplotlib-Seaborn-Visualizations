import matplotlib.pyplot as plt
import numpy as np

# --- Line Plot: y = x^2 ---
# Generate data for the line plot
x_line = np.linspace(-10, 10, 400) # 400 points between -10 and 10
y_line = x_line**2

plt.figure(figsize=(8, 6)) # Create a new figure for the line plot
plt.plot(x_line, y_line, color='blue', linestyle='-', linewidth=2, label='$y = x^2$') # Plot the line
plt.title('Line Plot of $y = x^2$', fontsize=16) # Add a title
plt.xlabel('X-axis', fontsize=12) # Add x-axis label
plt.ylabel('Y-axis', fontsize=12) # Add y-axis label
plt.grid(True, linestyle='--', alpha=0.7) # Add a grid
plt.legend(fontsize=10) # Add a legend
plt.tight_layout() # Adjust layout to prevent labels from overlapping
plt.savefig('line_plot.png') # Save the plot as a PNG file
plt.close() # Close the current figure to free up memory

# --- Scatter Plot of Random Points ---
# Generate random data for the scatter plot
np.random.seed(42) # For reproducibility
num_points = 100
x_scatter = np.random.rand(num_points) * 10 # 100 random points between 0 and 10
y_scatter = np.random.rand(num_points) * 10 # 100 random points between 0 and 10

plt.figure(figsize=(8, 6)) # Create a new figure for the scatter plot
plt.scatter(x_scatter, y_scatter, color='red', marker='o', s=50, alpha=0.7, label='Random Points') # Plot the scatter points
plt.title('Scatter Plot of Random Points', fontsize=16) # Add a title
plt.xlabel('X-axis', fontsize=12) # Add x-axis label
plt.ylabel('Y-axis', fontsize=12) # Add y-axis label
plt.grid(True, linestyle=':', alpha=0.6) # Add a grid
plt.legend(fontsize=10) # Add a legend
plt.tight_layout() # Adjust layout
plt.savefig('scatter_plot.png') # Save the plot as a PNG file
plt.close() # Close the current figure

print("Generated line_plot.png and scatter_plot.png")