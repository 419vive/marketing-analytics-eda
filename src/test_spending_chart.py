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

# Convert Income to numeric
df['Income'] = pd.to_numeric(
    df['Income'].astype(str).str.replace(r'[$,]', '', regex=True),
    errors='coerce'
)
# Fill missing values with median after conversion
median_income = df['Income'].median()
df['Income'] = df['Income'].fillna(median_income)

# Get spending columns
mnt_cols = [col for col in df.columns if 'Mnt' in col]
print(f"Spending columns found: {mnt_cols}")

# Calculate average spending by category
spending = pd.DataFrame(
    round(df[mnt_cols].mean(), 1), 
    columns=['Average']
).sort_values(by='Average').reset_index()

print("\nAverage spending by category:")
print(spending)

# Create figure with proper size to prevent overlap
plt.figure(figsize=(10, 6))

# Create a horizontal bar plot
ax = sns.barplot(x='Average', y='index', data=spending, palette='Blues')

# Labels and title
plt.ylabel('Product Category', fontsize=12)
plt.xlabel('Average Spending ($)', fontsize=12)
plt.title('Average Spending by Product Category', fontsize=14, pad=20)

# Add value labels on bars
for p, q in zip(ax.patches, spending['Average']):
    ax.text(
        x=q + 10,  # Position text to the right of bar
        y=p.get_y() + p.get_height()/2,  # Center vertically
        s=f'${q:.0f}',  # Format as currency
        ha="left",  # Left align
        va="center"  # Center vertically
    )

# Save the chart
plt.tight_layout()
plt.savefig('average_spending_by_category_fixed.png', dpi=300, bbox_inches='tight')
print("\n✅ Chart saved as 'average_spending_by_category_fixed.png'")
plt.show()