import matplotlib.pyplot as plt
import numpy as np

# This import is necessary for 3D plotting
from mpl_toolkits.mplot3d import Axes3D

# --- Generate 3D Data ---
np.random.seed(42) # For reproducibility
num_points_3d = 500
x_3d = np.random.rand(num_points_3d) * 10
y_3d = np.random.rand(num_points_3d) * 10
z_3d = np.random.rand(num_points_3d) * 10

# Generate a fourth dimension for coloring (e.g., density or magnitude)
colors = np.sqrt(x_3d**2 + y_3d**2 + z_3d**2) # Example: distance from origin

# --- Create 3D Scatter Plot ---
fig = plt.figure(figsize=(10, 8)) # Create a figure
ax = fig.add_subplot(111, projection='3d') # Add a 3D subplot to the figure

# Plot the 3D scatter points
scatter = ax.scatter(x_3d, y_3d, z_3d,
                     c=colors, # Color points based on the 'colors' array
                     cmap='viridis', # Colormap to use (e.g., 'viridis', 'plasma', 'magma')
                     marker='o', # Marker shape
                     s=50, # Marker size
                     alpha=0.8) # Transparency

# Add labels to all axes
ax.set_xlabel('X-axis (Random 1)', fontsize=12)
ax.set_ylabel('Y-axis (Random 2)', fontsize=12)
ax.set_zlabel('Z-axis (Random 3)', fontsize=12)

# Add a title
ax.set_title('3D Scatter Plot of Random Data', fontsize=16)

# Add a color bar to indicate the mapping of colors to values
cbar = fig.colorbar(scatter, shrink=0.6, aspect=10)
cbar.set_label('Color Intensity (e.g., Magnitude)', fontsize=10)

plt.tight_layout() # Adjust layout
plt.savefig('scatter3d.png') # Save the plot as a PNG file
plt.close()

print("Generated scatter3d.png")