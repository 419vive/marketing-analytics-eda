import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import os

# Set working directory
script_dir = os.path.dirname(os.path.abspath(__file__))
os.chdir(script_dir)

# Load data
df = pd.read_csv('marketing_data.csv')

# Clean column names
df.columns = df.columns.str.strip().str.replace(r"\s+", "_", regex=True)

# Get channel columns
channel_cols = [col for col in df.columns if 'Num' in col]
print(f"Channel columns found: {channel_cols}")

# Calculate average channel usage
channels = pd.DataFrame(
    round(df[channel_cols].mean(), 1), 
    columns=['Average']
).sort_values(by='Average').reset_index()

print("\nAverage channel usage:")
print(channels)

# Create figure with proper size to prevent overlap
plt.figure(figsize=(10, 6))

# Create a horizontal bar plot
ax = sns.barplot(x='Average', y='index', data=channels, palette='Blues')

# Labels and title with proper font sizes
plt.ylabel('Channel Type', fontsize=12)
plt.xlabel('Average Usage', fontsize=12)
plt.title('Average Channel Usage by Customers', fontsize=14, pad=20)

# Add value labels on bars with better positioning
for p, q in zip(ax.patches, channels['Average']):
    ax.text(x=q + 0.2,  # Position to the right
            y=p.get_y() + p.get_height()/2,  # Center vertically
            s=f'{q:.1f}',  # Format with 1 decimal
            ha="left",  # Left align
            va="center",  # Center vertically
            fontsize=10)

# Save the chart with high quality
plt.tight_layout()
plt.savefig('average_channels_usage_fixed.png', dpi=300, bbox_inches='tight')
print("\n✅ Chart saved as 'average_channels_usage_fixed.png'")
plt.show()