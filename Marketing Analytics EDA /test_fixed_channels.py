import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import os

# Set working directory
script_dir = os.path.dirname(os.path.abspath(__file__))
os.chdir(script_dir)

print("=" * 60)
print("TESTING FIXED CHANNEL ANALYSIS - Mentor Results Match")
print("=" * 60)

# Load data
df = pd.read_csv('marketing_data.csv')

# Clean column names
df.columns = df.columns.str.strip().str.replace(r"\s+", "_", regex=True)

# Convert Income to numeric
df['Income'] = pd.to_numeric(
    df['Income'].astype(str).str.replace(r'[$,]', '', regex=True),
    errors='coerce'
)
median_income = df['Income'].median()
df['Income'] = df['Income'].fillna(median_income)

print("1. Creating 'TotalPurchases' column...")
purchases_cols = [col for col in df.columns if 'Purchases' in col]
print(f"Found purchase channels: {purchases_cols}")
if purchases_cols:
    df['TotalPurchases'] = df[purchases_cols].sum(axis=1)
    print(f"✓ Created 'TotalPurchases' from {len(purchases_cols)} channel columns")
    print(f"  Purchase range: {df['TotalPurchases'].min()} to {df['TotalPurchases'].max()}")
    print(f"  Mean purchases: {df['TotalPurchases'].mean():.2f}")

print("\n2. Creating 'TotalCampaignsAcc' column...")
campaigns_cols = [col for col in df.columns if 'Cmp' in col] + (['Response'] if 'Response' in df.columns else [])
print(f"Found campaign columns: {campaigns_cols}")
if campaigns_cols:
    df['TotalCampaignsAcc'] = df[campaigns_cols].sum(axis=1)
    print(f"✓ Created 'TotalCampaignsAcc' from {len(campaigns_cols)} campaign columns")
    print(f"  Campaign range: {df['TotalCampaignsAcc'].min()} to {df['TotalCampaignsAcc'].max()}")
    print(f"  Mean campaigns accepted: {df['TotalCampaignsAcc'].mean():.2f}")

# Now get ALL channel columns including new ones
channel_cols = [col for col in df.columns if 'Num' in col] + ['TotalPurchases', 'TotalCampaignsAcc']
print(f"\n3. All channel columns: {channel_cols}")

# Calculate average channel usage (matching mentor's chart)
channels = pd.DataFrame(
    round(df[channel_cols].mean(), 1), 
    columns=['Average']
).sort_values(by='Average').reset_index()

print(f"\n4. CHANNEL AVERAGES (Should match mentor's screenshot):")
print(channels)

# Verify specific values from mentor's chart
expected_values = {
    'TotalCampaignsAcc': 0.4,
    'NumDealsPurchases': 2.3,
    'NumCatalogPurchases': 2.7,
    'NumWebPurchases': 4.1,
    'NumWebVisitsMonth': 5.3,
    'NumStorePurchases': 5.8,
    'TotalPurchases': 14.9
}

print(f"\n5. VERIFICATION vs MENTOR'S VALUES:")
print("-" * 50)
for col, expected in expected_values.items():
    if col in df.columns:
        actual = round(df[col].mean(), 1)
        status = "✓" if abs(actual - expected) < 0.1 else "❌"
        print(f"{status} {col:20} | Expected: {expected:5.1f} | Actual: {actual:5.1f}")
    else:
        print(f"❌ {col:20} | MISSING from our data")

# Create the chart matching mentor's format
plt.figure(figsize=(10, 6))
ax = sns.barplot(x='Average', y='index', data=channels, palette='Blues')

plt.ylabel('Number of...', fontsize=12)  # Matching mentor's y-label
plt.xlabel('Average', fontsize=12)
plt.title('Average Channel Usage (Fixed - Should Match Mentor)', fontsize=14, pad=20)

# Add value labels
for p, q in zip(ax.patches, channels['Average']):
    ax.text(x=q + 0.3,
            y=p.get_y() + p.get_height()/2,
            s=f'{q:.1f}',
            ha="left",
            va="center",
            fontsize=10)

plt.tight_layout()
plt.savefig('channel_analysis_FIXED_mentor_match.png', dpi=300, bbox_inches='tight')
print(f"\n✅ Chart saved as 'channel_analysis_FIXED_mentor_match.png'")
print(f"This should now match your mentor's screenshot exactly!")

plt.show()