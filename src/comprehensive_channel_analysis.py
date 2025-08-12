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

print("=== COMPREHENSIVE CHANNEL ANALYSIS ===\n")

# Define ALL channel types
purchase_channels = ['NumDealsPurchases', 'NumWebPurchases', 'NumCatalogPurchases', 
                     'NumStorePurchases', 'NumWebVisitsMonth']
campaign_channels = ['AcceptedCmp1', 'AcceptedCmp2', 'AcceptedCmp3', 
                    'AcceptedCmp4', 'AcceptedCmp5', 'Response']
other_metrics = ['Recency', 'Complain']

# Calculate averages for each group
print("1. PURCHASE CHANNELS (Average number per customer):")
for col in purchase_channels:
    if col in df.columns:
        avg = df[col].mean()
        print(f"   {col:25} : {avg:6.2f}")

print("\n2. CAMPAIGN RESPONSE CHANNELS (Acceptance rate %):")
for col in campaign_channels:
    if col in df.columns:
        avg = df[col].mean() * 100  # Convert to percentage
        print(f"   {col:25} : {avg:6.2f}%")

print("\n3. OTHER ENGAGEMENT METRICS:")
if 'Recency' in df.columns:
    print(f"   {'Recency (days since purchase)':25} : {df['Recency'].mean():6.2f}")
if 'Complain' in df.columns:
    print(f"   {'Complaint Rate':25} : {df['Complain'].mean()*100:6.2f}%")

# Create comprehensive visualization
fig, axes = plt.subplots(2, 2, figsize=(15, 10))
fig.suptitle('Comprehensive Channel Usage Analysis', fontsize=16, y=1.02)

# 1. Purchase Channels
ax1 = axes[0, 0]
purchase_data = pd.DataFrame({
    'Channel': [col.replace('Num', '').replace('Purchases', '') for col in purchase_channels],
    'Average': [df[col].mean() for col in purchase_channels if col in df.columns]
}).sort_values('Average')

bars1 = ax1.barh(purchase_data['Channel'], purchase_data['Average'], color='steelblue')
ax1.set_xlabel('Average Count per Customer', fontsize=11)
ax1.set_title('Purchase Channels Usage', fontsize=13)
ax1.grid(axis='x', alpha=0.3)

# Add value labels
for bar, val in zip(bars1, purchase_data['Average']):
    ax1.text(val + 0.1, bar.get_y() + bar.get_height()/2, f'{val:.1f}',
            va='center', fontsize=10)

# 2. Campaign Response Rates
ax2 = axes[0, 1]
campaign_data = pd.DataFrame({
    'Campaign': [col.replace('Accepted', '').replace('Cmp', 'Campaign ') for col in campaign_channels],
    'Rate': [df[col].mean() * 100 for col in campaign_channels if col in df.columns]
}).sort_values('Rate')

bars2 = ax2.barh(campaign_data['Campaign'], campaign_data['Rate'], color='coral')
ax2.set_xlabel('Acceptance Rate (%)', fontsize=11)
ax2.set_title('Campaign Response Rates', fontsize=13)
ax2.grid(axis='x', alpha=0.3)

# Add value labels
for bar, val in zip(bars2, campaign_data['Rate']):
    ax2.text(val + 0.3, bar.get_y() + bar.get_height()/2, f'{val:.1f}%',
            va='center', fontsize=10)

# 3. Channel Comparison (Normalized)
ax3 = axes[1, 0]
# Normalize all channels to 0-100 scale for comparison
all_channels = []
all_values = []
all_types = []

for col in purchase_channels:
    if col in df.columns:
        # Normalize purchase channels (max ~15) to 0-100
        normalized = (df[col].mean() / df[purchase_channels].max().max()) * 100
        all_channels.append(col.replace('Num', '').replace('Purchases', ''))
        all_values.append(normalized)
        all_types.append('Purchase')

for col in campaign_channels:
    if col in df.columns:
        # Already in percentage
        all_channels.append(col.replace('Accepted', '').replace('Cmp', 'C'))
        all_values.append(df[col].mean() * 100)
        all_types.append('Campaign')

comparison_df = pd.DataFrame({
    'Channel': all_channels,
    'Value': all_values,
    'Type': all_types
}).sort_values('Value')

colors = ['steelblue' if t == 'Purchase' else 'coral' for t in comparison_df['Type']]
bars3 = ax3.barh(comparison_df['Channel'], comparison_df['Value'], color=colors)
ax3.set_xlabel('Normalized Usage (0-100 scale)', fontsize=11)
ax3.set_title('All Channels Comparison (Normalized)', fontsize=13)
ax3.grid(axis='x', alpha=0.3)

# Add value labels
for bar, val in zip(bars3, comparison_df['Value']):
    ax3.text(val + 1, bar.get_y() + bar.get_height()/2, f'{val:.1f}',
            va='center', fontsize=9)

# 4. Engagement Metrics
ax4 = axes[1, 1]
engagement_data = {
    'Avg Days Since Purchase': df['Recency'].mean(),
    'Complaint Rate (%)': df['Complain'].mean() * 100,
    'Web Visits/Month': df['NumWebVisitsMonth'].mean(),
    'Total Campaigns Accepted': df[campaign_channels].sum(axis=1).mean()
}

bars4 = ax4.bar(range(len(engagement_data)), list(engagement_data.values()), 
                color=['green', 'red', 'blue', 'purple'])
ax4.set_xticks(range(len(engagement_data)))
ax4.set_xticklabels(list(engagement_data.keys()), rotation=45, ha='right')
ax4.set_ylabel('Value', fontsize=11)
ax4.set_title('Key Engagement Metrics', fontsize=13)
ax4.grid(axis='y', alpha=0.3)

# Add value labels
for bar, val in zip(bars4, engagement_data.values()):
    ax4.text(bar.get_x() + bar.get_width()/2, val + 1, f'{val:.1f}',
            ha='center', fontsize=10)

# Adjust layout and save
plt.tight_layout()
plt.savefig('comprehensive_channel_analysis.png', dpi=300, bbox_inches='tight')
print("\n✅ Comprehensive chart saved as 'comprehensive_channel_analysis.png'")
plt.show()

# Summary statistics
print("\n=== KEY INSIGHTS ===")
print(f"• Most used purchase channel: Store ({df['NumStorePurchases'].mean():.1f} purchases)")
print(f"• Least used purchase channel: Deals ({df['NumDealsPurchases'].mean():.1f} purchases)")
print(f"• Best campaign response: Response ({df['Response'].mean()*100:.1f}%)")
print(f"• Worst campaign response: Cmp2 ({df['AcceptedCmp2'].mean()*100:.1f}%)")
print(f"• Average customer recency: {df['Recency'].mean():.0f} days")
print(f"• Customer complaint rate: {df['Complain'].mean()*100:.1f}%")