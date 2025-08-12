import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Set working directory
script_dir = os.path.dirname(os.path.abspath(__file__))
os.chdir(script_dir)

print("=" * 60)
print("CHECKING CAMPAIGN SUCCESS CHART GENERATION")
print("=" * 60)

# Load data
df = pd.read_csv('marketing_data.csv')
df.columns = df.columns.str.strip().str.replace(r"\s+", "_", regex=True)

print("1. Data loaded successfully")
print(f"   Columns: {list(df.columns)}")

# Check if campaign columns exist
campaign_cols = ['AcceptedCmp1', 'AcceptedCmp2', 'AcceptedCmp3', 'AcceptedCmp4', 'AcceptedCmp5', 'Response']
missing_cols = [col for col in campaign_cols if col not in df.columns]

if missing_cols:
    print(f"❌ Missing campaign columns: {missing_cols}")
else:
    print("✓ All campaign columns found")

# Calculate success rates
print(f"\n2. Campaign success rates:")
cam_success = pd.DataFrame(
    df[campaign_cols].mean() * 100,
    columns=['Percent']
).reset_index()

print(cam_success)

# Check if chart exists
chart_path = 'marketing_campaign_success_rate.png'
if os.path.exists(chart_path):
    stat = os.stat(chart_path)
    print(f"\n3. ✓ Chart EXISTS at: {chart_path}")
    print(f"   File size: {stat.st_size} bytes")
    print(f"   Last modified: {stat.st_mtime}")
else:
    print(f"\n3. ❌ Chart NOT FOUND at: {chart_path}")

# Try to generate the chart (matching the script exactly)
print(f"\n4. Generating chart...")

try:
    # Exact code from marketing_analysis.py lines 1867-1893
    plt.figure(figsize=(10, 6))
    ax = sns.barplot(x='Percent', y='index', data=cam_success.sort_values('Percent'), palette='Blues')
    plt.xlabel('Accepted (%)', fontsize=12)
    plt.ylabel('Campaign', fontsize=12) 
    plt.title('Marketing Campaign Success Rate', size=18, pad=20)

    for i, (index, row) in enumerate(cam_success.sort_values('Percent').iterrows()):
        ax.text(row['Percent'] + 0.2, i, f'{row["Percent"]:.1f}%', 
                va='center', fontsize=10)

    plt.subplots_adjust(left=0.2, right=0.95, top=0.9, bottom=0.1)
    plt.tight_layout()
    plt.savefig('marketing_campaign_success_rate_CHECK.png', dpi=300, bbox_inches='tight')
    plt.close()
    
    print("✅ Chart generated successfully as 'marketing_campaign_success_rate_CHECK.png'")

except Exception as e:
    print(f"❌ Error generating chart: {e}")

# List all PNG files to see what's available
print(f"\n5. All PNG files in directory:")
png_files = [f for f in os.listdir('.') if f.endswith('.png')]
for f in sorted(png_files):
    print(f"   {f}")

print(f"\n" + "=" * 60)
print("DIAGNOSIS COMPLETE")
print("=" * 60)