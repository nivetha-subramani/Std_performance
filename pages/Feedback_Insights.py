import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("data/finalDataset0.2.csv")

print("✅ Feedback Dataset Loaded Successfully")
print(df.head())

# Basic Info
print("\nDataset Info:")
print(df.info())

# Summary statistics
print("\nSummary Statistics:")
print(df.describe())

# Feedback category distribution
plt.figure(figsize=(8,5))
# Use the 'teaching' column for countplot since 'FeedbackCategory' does not exist
sns.countplot(data=df, x='teaching', palette='viridis')
plt.title("Teaching Feedback Distribution")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# Average rating per category
if 'Rating' in df.columns:
    avg_rating = df.groupby('FeedbackCategory')['Rating'].mean().reset_index()
    plt.figure(figsize=(8,5))
    sns.barplot(data=avg_rating, x='FeedbackCategory', y='Rating', palette='coolwarm')
    plt.title("Average Rating per Feedback Category")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

# Save processed feedback insights
df.to_csv("processed_feedback.csv", index=False)
print("💾 Processed feedback data saved as processed_feedback.csv")
