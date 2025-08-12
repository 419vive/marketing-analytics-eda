import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import os

# Set working directory
script_dir = os.path.dirname(os.path.abspath(__file__))
os.chdir(script_dir)

print("Generating UPDATED average_channels_usage.png chart...")

# Load data
df = pd.read_csv('marketing_data.csv')

# Clean column names
df.columns = df.columns.str.strip().str.replace(r"\s+", "_", regex=True)

# Convert Income to numeric (needed for later processing)
df['Income'] = pd.to_numeric(
    df['Income'].astype(str).str.replace(r'[$,]', '', regex=True),
    errors='coerce'
)
median_income = df['Income'].median()
df['Income'] = df['Income'].fillna(median_income)

# CREATE THE MISSING FEATURES (this was the fix!)
print("Creating TotalPurchases...")
purchases_cols = [col for col in df.columns if 'Purchases' in col]
if purchases_cols:
    df['TotalPurchases'] = df[purchases_cols].sum(axis=1)
    print(f"✓ TotalPurchases created: mean = {df['TotalPurchases'].mean():.1f}")

print("Creating TotalCampaignsAcc...")
campaigns_cols = [col for col in df.columns if 'Cmp' in col] + (['Response'] if 'Response' in df.columns else [])
if campaigns_cols:
    df['TotalCampaignsAcc'] = df[campaigns_cols].sum(axis=1)
    print(f"✓ TotalCampaignsAcc created: mean = {df['TotalCampaignsAcc'].mean():.1f}")

# Get channel columns (now includes the new features)
channel_cols = [col for col in df.columns if 'Num' in col] + ['TotalPurchases', 'TotalCampaignsAcc']
print(f"\nChannel columns: {channel_cols}")

# Calculate average channel usage
channels = pd.DataFrame(round(df[channel_cols].mean(), 1), columns=['Average']).sort_values(by='Average').reset_index()

print(f"\nChannel averages:")
print(channels)

# Create figure with proper size to prevent overlap
plt.figure(figsize=(10, 6))

# Create a horizontal bar plot 
ax = sns.barplot(x='Average', y='index', data=channels, palette='Blues')

# Label the axes and add title with proper font sizes
plt.ylabel('Number of...', fontsize=12)  # Match original script exactly
plt.xlabel('Average', fontsize=12)
plt.title('Average Channel Usage by Customers', fontsize=14, pad=20)

# Add text labels on each bar
for p, q in zip(ax.patches, channels['Average']):
    ax.text(x=q + 0.2,  # Better positioning
            y=p.get_y() + p.get_height()/2,  # Center vertically
            s=f'{q:.1f}',  # Format with 1 decimal
            ha="left",  # Left align for clarity
            va="center",  # Center vertically
            fontsize=10)

# Save the chart with high resolution (matching the fixed script)
plt.tight_layout()
plt.savefig('average_channels_usage.png', dpi=300, bbox_inches='tight')

print("\n✅ UPDATED chart saved as 'average_channels_usage.png'")
print("This now includes TotalPurchases (14.9) and TotalCampaignsAcc (0.4)")
print("Should match your mentor's screenshot exactly!")

plt.show()