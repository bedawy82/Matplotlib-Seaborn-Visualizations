import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# --- Apply Seaborn Theme ---
sns.set_theme(style="white") # A clean white background for the heatmap

# --- Generate Sample Data for Correlation ---
# Create a DataFrame with several numerical features
np.random.seed(42) # For reproducibility
data_corr = {
    'Feature_A': np.random.rand(100) * 10,
    'Feature_B': np.random.rand(100) * 5 + 2 * np.random.rand(100) * 10, # B somewhat related to A
    'Feature_C': np.random.rand(100) * 8 - 3 * np.random.rand(100) * 5, # C somewhat inversely related to A
    'Feature_D': np.random.normal(0, 1, 100),
    'Feature_E': np.random.rand(100) * 20
}
df_corr = pd.DataFrame(data_corr)

# Introduce a strong correlation between A and B
df_corr['Feature_B'] = df_corr['Feature_A'] * 0.7 + np.random.normal(0, 0.5, 100)
# Introduce a strong inverse correlation between C and A
df_corr['Feature_C'] = -df_corr['Feature_A'] * 0.5 + np.random.normal(0, 0.8, 100)


# --- Compute Correlation Matrix ---
correlation_matrix = df_corr.corr()

# --- Display Heatmap ---
plt.figure(figsize=(9, 7)) # Adjust figure size for better readability
# Using a diverging colormap ('coolwarm', 'RdBu', 'BrBG') is good for correlations,
# as it highlights positive (one color) and negative (another color) correlations.
sns.heatmap(correlation_matrix,
            annot=True, # Display correlation values on the heatmap
            cmap='coolwarm', # Diverging colormap
            fmt=".2f", # Format annotations to two decimal places
            linewidths=.5, # Add lines between cells
            cbar_kws={'label': 'Correlation Coefficient'}) # Label for the color bar

plt.title('Correlation Heatmap of Numerical Features', fontsize=16)
plt.xticks(rotation=45, ha='right') # Rotate x-axis labels for better readability
plt.yticks(rotation=0) # Keep y-axis labels horizontal
plt.tight_layout()
plt.savefig('heatmap.png')
plt.close()

print("Generated heatmap.png")