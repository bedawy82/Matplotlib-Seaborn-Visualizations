import matplotlib.pyplot as plt
import numpy as np

# --- Generate Sample Data ---
# Data for Bar Chart
categories = ['A', 'B', 'C', 'D', 'E']
values = np.array([23, 45, 56, 12, 39])

# Data for Histogram
data_hist = np.random.normal(loc=0, scale=1, size=1000) # 1000 points from a normal distribution

# --- Create Subplots ---
# Create a figure and a set of subplots (1 row, 2 columns)
fig, axes = plt.subplots(1, 2, figsize=(14, 6)) # fig is the figure, axes is an array of subplot axes

# --- Subplot 1: Bar Chart ---
ax1 = axes[0] # Access the first subplot
bars = ax1.bar(categories, values, color=['skyblue', 'lightcoral', 'lightgreen', 'orange', 'plum'], label='Category Values')
ax1.set_title('Bar Chart of Category Values', fontsize=14)
ax1.set_xlabel('Category', fontsize=12)
ax1.set_ylabel('Value', fontsize=12)
ax1.grid(axis='y', linestyle='--', alpha=0.7) # Gridlines only on y-axis
ax1.legend(fontsize=10)

# Add annotations to the bar chart
for bar in bars:
    yval = bar.get_height()
    ax1.annotate(f'{yval}', xy=(bar.get_x() + bar.get_width() / 2, yval),
                 xytext=(0, 3), # 3 points vertical offset
                 textcoords="offset points",
                 ha='center', va='bottom', fontsize=9)

# Add an arrow annotation to a specific bar
ax1.annotate('Highest Value', xy=(categories.index('C'), values[2]), xytext=(categories.index('C') + 0.5, values[2] + 15),
             arrowprops=dict(facecolor='black', shrink=0.05),
             fontsize=10, color='darkgreen')

# --- Subplot 2: Histogram ---
ax2 = axes[1] # Access the second subplot
ax2.hist(data_hist, bins=30, color='teal', edgecolor='black', alpha=0.8, label='Data Distribution')
ax2.set_title('Histogram of Normally Distributed Data', fontsize=14)
ax2.set_xlabel('Value', fontsize=12)
ax2.set_ylabel('Frequency', fontsize=12)
ax2.grid(axis='both', linestyle=':', alpha=0.6) # Gridlines on both axes
ax2.legend(fontsize=10)

# Add an annotation to the peak of the histogram (approximate)
# Find the bin with the highest frequency
counts, bins = np.histogram(data_hist, bins=30)
max_count_idx = np.argmax(counts)
peak_x = (bins[max_count_idx] + bins[max_count_idx+1]) / 2
peak_y = counts[max_count_idx]

ax2.annotate('Distribution Peak', xy=(peak_x, peak_y), xytext=(peak_x + 2, peak_y + 50),
             arrowprops=dict(facecolor='purple', shrink=0.05, width=1, headwidth=8),
             fontsize=10, color='purple')


plt.suptitle('Multi-Panel Figure: Bar Chart and Histogram', fontsize=18, y=1.02) # Overall title for the figure
plt.tight_layout(rect=[0, 0.03, 1, 0.98]) # Adjust layout, leaving space for suptitle
plt.savefig('subplots.png') # Save the entire figure
plt.close()

print("Generated subplots.png")