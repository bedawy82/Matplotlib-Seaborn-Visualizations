import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# --- Apply Seaborn Theme and Palette ---
sns.set_theme(style="ticks") # Another style for this set of plots
sns.set_palette("pastel") # A lighter, more muted palette

# --- Generate Sample Data ---
# Data for Distribution Plots (Box and Violin)
data_dist = {
    'Group': np.random.choice(['A', 'B', 'C'], 300),
    'Value': np.concatenate([
        np.random.normal(loc=10, scale=2, size=100), # Group A
        np.random.normal(loc=15, scale=3, size=100), # Group B
        np.random.normal(loc=12, scale=1.5, size=100) # Group C
    ])
}
df_dist = pd.DataFrame(data_dist)

# Data for Categorical Plots (Bar and Count)
data_cat = {
    'Product': np.random.choice(['Laptop', 'Mouse', 'Keyboard', 'Monitor'], 200),
    'Sales': np.random.randint(50, 200, 200),
    'Region': np.random.choice(['North', 'South', 'East', 'West'], 200)
}
df_cat = pd.DataFrame(data_cat)

# --- Box Plot and Violin Plot ---
plt.figure(figsize=(12, 6))
# Create subplots within this figure (1 row, 2 columns)
ax1 = plt.subplot(1, 2, 1) # First subplot for box plot
sns.boxplot(x='Group', y='Value', data=df_dist, palette='deep', ax=ax1) # Use 'deep' palette
ax1.set_title('Box Plot of Value by Group', fontsize=14)
ax1.set_xlabel('Group', fontsize=12)
ax1.set_ylabel('Value', fontsize=12)
ax1.grid(axis='y', linestyle='--', alpha=0.6)

ax2 = plt.subplot(1, 2, 2) # Second subplot for violin plot
sns.violinplot(x='Group', y='Value', data=df_dist, palette='dark', inner='quartile', ax=ax2) # Use 'dark' palette, show quartiles
ax2.set_title('Violin Plot of Value by Group', fontsize=14)
ax2.set_xlabel('Group', fontsize=12)
ax2.set_ylabel('Value', fontsize=12)
ax2.grid(axis='y', linestyle='--', alpha=0.6)

plt.suptitle('Comparison of Box and Violin Plots', fontsize=16, y=1.02)
plt.tight_layout(rect=[0, 0.03, 1, 0.98]) # Adjust layout to make space for suptitle
plt.savefig('box_violin.png')
plt.close()

# --- Bar Plot and Count Plot ---
plt.figure(figsize=(14, 6))
# Create subplots within this figure (1 row, 2 columns)
ax3 = plt.subplot(1, 2, 1) # First subplot for bar plot
# Bar plot: shows the mean of 'Sales' for each 'Product'
sns.barplot(x='Product', y='Sales', data=df_cat, ci=None, palette='viridis', ax=ax3) # ci=None removes confidence intervals
ax3.set_title('Mean Sales by Product', fontsize=14)
ax3.set_xlabel('Product', fontsize=12)
ax3.set_ylabel('Average Sales', fontsize=12)
ax3.grid(axis='y', linestyle='--', alpha=0.6)


ax4 = plt.subplot(1, 2, 2) # Second subplot for count plot
# Count plot: shows the count of observations for each 'Product'
sns.countplot(x='Product', data=df_cat, palette='plasma', ax=ax4)
ax4.set_title('Count of Products Sold', fontsize=14)
ax4.set_xlabel('Product', fontsize=12)
ax4.set_ylabel('Number of Sales Entries', fontsize=12)
ax4.grid(axis='y', linestyle='--', alpha=0.6)


plt.suptitle('Comparison of Bar and Count Plots', fontsize=16, y=1.02)
plt.tight_layout(rect=[0, 0.03, 1, 0.98])
plt.savefig('bar_count.png')
plt.close()

print("\n--- Insights from Distribution & Categorical Plots ---")
print("Box vs. Violin Plots:")
print("- Box plots show median, quartiles (IQR), and outliers, summarizing central tendency and spread.")
print("- Violin plots provide a richer view of the data distribution, showing density (like a smoothed histogram) at different values, alongside the quartile information (if 'inner' is set). They are good for seeing multimodal distributions or skewness that a box plot might hide.")
print("Bar vs. Count Plots:")
print("- Bar plots (like sns.barplot) typically show the central tendency (e.g., mean, median) of a numerical variable for different categories. By default, they plot the mean and show confidence intervals.")
print("- Count plots (sns.countplot) simply show the number of observations (counts) in each category of a categorical variable. They are essentially bar plots where the y-axis is implicitly the count.")
print("Generated box_violin.png and bar_count.png")