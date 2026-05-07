import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load the survey data
df = pd.read_csv('survey.csv')

# Rename columns
df.columns = [
    'Timestamp', 'Age', 'Usage_Frequency', 'Driver_Behaviour',
    'Safety', 'Unprofessional_Experience', 'Night_Rides',
    'Cancelled_Ride', 'Price_Impact', 'Top_Priority'
]

# Count values
behaviour_counts = df['Driver_Behaviour'].value_counts()
safety_counts    = df['Safety'].value_counts()
price_counts     = df['Price_Impact'].value_counts()
priority_counts  = df['Top_Priority'].value_counts()

# ── Plot Setup ───────────────────────────────────────────────────
sns.set_style("whitegrid")
colors = ['#E91E8C', '#F06292', '#F48FB1', '#FCE4EC', '#C2185B', '#AD1457']

fig, axes = plt.subplots(2, 2, figsize=(16, 12))  # ← bigger figure

fig.suptitle('Yango/InDrive Female Rider Experience in Pakistan\nSurvey Analysis',
             fontsize=16, fontweight='bold', y=2)  # ← y adjusted

# ── Chart 1: Driver Behaviour ─────────────────────────────────────
sns.barplot(x=behaviour_counts.index, y=behaviour_counts.values,
            hue=behaviour_counts.index,
            palette=colors[:len(behaviour_counts)],
            legend=False, ax=axes[0, 0])
axes[0, 0].set_title('Driver Behaviour Rating', fontweight='bold', pad=10)
axes[0, 0].set_xlabel('Rating')
axes[0, 0].set_ylabel('Number of Responses')
for i, v in enumerate(behaviour_counts.values):
    axes[0, 0].text(i, v + 0.1, str(v), ha='center', fontweight='bold')

# ── Chart 2: Safety ───────────────────────────────────────────────
sns.barplot(x=safety_counts.index, y=safety_counts.values,
            hue=safety_counts.index,
            palette=colors[:len(safety_counts)],
            legend=False, ax=axes[0, 1])
axes[0, 1].set_title('Do You Feel Safe During Rides?', fontweight='bold', pad=10)
axes[0, 1].set_xlabel('Response')
axes[0, 1].set_ylabel('Number of Responses')
for i, v in enumerate(safety_counts.values):
    axes[0, 1].text(i, v + 0.1, str(v), ha='center', fontweight='bold')

# ── Chart 3: Price Impact ─────────────────────────────────────────
sns.barplot(x=price_counts.index, y=price_counts.values,
            hue=price_counts.index,
            palette=colors[:len(price_counts)],
            legend=False, ax=axes[1, 0])
axes[1, 0].set_title('Impact of Price Increase', fontweight='bold', pad=10)
axes[1, 0].set_xlabel('Response')
axes[1, 0].set_ylabel('Number of Responses')
axes[1, 0].tick_params(axis='x', rotation=25)       # ← more rotation
for i, v in enumerate(price_counts.values):
    axes[1, 0].text(i, v + 0.1, str(v), ha='center', fontweight='bold')

# ── Chart 4: Top Priority ─────────────────────────────────────────
sns.barplot(x=priority_counts.index, y=priority_counts.values,
            hue=priority_counts.index,
            palette=colors[:len(priority_counts)],
            legend=False, ax=axes[1, 1])
axes[1, 1].set_title('What Matters Most When Choosing App?', fontweight='bold', pad=10)
axes[1, 1].set_xlabel('Priority')
axes[1, 1].set_ylabel('Number of Responses')
for i, v in enumerate(priority_counts.values):
    axes[1, 1].text(i, v + 0.1, str(v), ha='center', fontweight='bold')

plt.tight_layout(rect=[0, 0, 1, 0.95])
plt.subplots_adjust(hspace=0.5)  # ← add this line
plt.savefig('survey_analysis.png', dpi=150, bbox_inches='tight')
plt.show()
print("\nChart saved as survey_analysis.png")