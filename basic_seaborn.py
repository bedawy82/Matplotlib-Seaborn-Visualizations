import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# --- Apply Seaborn Theme and Palette ---
# Set a stylish Seaborn theme for all plots
sns.set_theme(style="whitegrid")
# Choose a color palette. 'viridis', 'plasma', 'magma', 'cividis', 'crest', 'flare' are good choices.
# You can also use categorical palettes like 'deep', 'pastel', 'bright'.
sns.set_palette("viridis")

# --- Generate Sample Data ---
# Data for Line Plot (e.g., a simple sine wave)
x_line = np.linspace(0, 10, 200)
y_line = np.sin(x_line) + np.random.normal(0, 0.2, 200) # Add some noise
line_df = pd.DataFrame({'Time': x_line, 'Value': y_line})

# Data for Scatter Plot (random points with a slight trend)
np.random.seed(42) # For reproducibility
num_points_scatter = 150
x_scatter = np.random.rand(num_points_scatter) * 10
y_scatter = 2 * x_scatter + np.random.normal(0, 2, num_points_scatter) # Linear trend + noise
scatter_df = pd.DataFrame({'Feature_A': x_scatter, 'Feature_B': y_scatter})

# --- Create Line Plot ---
plt.figure(figsize=(10, 6)) # Set figure size
sns.lineplot(x='Time', y='Value', data=line_df, color='skyblue', linewidth=2)
plt.title('Seaborn Line Plot: Sine Wave with Noise', fontsize=16)
plt.xlabel('Time Units', fontsize=12)
plt.ylabel('Observed Value', fontsize=12)
plt.grid(True, linestyle='--', alpha=0.7) # Matplotlib grid for finer control
plt.tight_layout()
plt.savefig('lineplot.png')
plt.close()

# --- Create Scatter Plot ---
plt.figure(figsize=(10, 6)) # Set figure size
# Using hue to add another dimension for coloring points based on a condition (e.g., if Feature_A > 5)
scatter_df['Category'] = np.where(scatter_df['Feature_A'] > 5, 'High A', 'Low A')
sns.scatterplot(x='Feature_A', y='Feature_B', data=scatter_df,
                hue='Category', # Color points based on 'Category' column
                style='Category', # Vary marker style based on 'Category'
                s=100, # Marker size
                alpha=0.8, # Transparency
                markers={'Low A': 'o', 'High A': 'X'}) # Custom markers for hue categories
plt.title('Seaborn Scatter Plot: Feature A vs Feature B', fontsize=16)
plt.xlabel('Feature A Value', fontsize=12)
plt.ylabel('Feature B Value', fontsize=12)
plt.grid(True, linestyle=':', alpha=0.6) # Matplotlib grid
plt.tight_layout()
plt.savefig('scatterplot.png')
plt.close()

print("Generated lineplot.png and scatterplot.png")