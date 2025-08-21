import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("data/performance_dataset.csv")

print("✅ Performance Dataset Loaded Successfully")
print(df.head())

# Basic Info
print("\nDataset Info:")
print(df.info())

# Summary statistics
print("\nSummary Statistics:")
print(df.describe())

# Performance trend over time
if 'Date' in df.columns:
    df['Date'] = pd.to_datetime(df['Date'])
    trend = df.groupby('Date')['Performance_Score'].mean()
    plt.figure(figsize=(10,5))
    plt.plot(trend.index, trend.values, marker='o')
    plt.title("Performance Trend Over Time")
    plt.xlabel("Date")
    plt.ylabel("Average Performance Score")
    plt.grid(True)
    plt.tight_layout()
    plt.show()

# Performance by Department
if 'Department' in df.columns:
    plt.figure(figsize=(8,5))
    sns.boxplot(data=df, x='Department', y='PerformanceScore', palette='Set2')
    plt.title("Performance by Department")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

# Save processed performance insights
df.to_csv("processed_performance.csv", index=False)
print("💾 Processed performance data saved as processed_performance.csv")
