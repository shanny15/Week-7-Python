

# 1. Import Libraries
# -------------------------
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# -------------------------
# 2. Load Data
# -------------------------
# Replace 'your_dataset.csv' with your actual file path
df = pd.read_csv('your_dataset.csv')

# Display first 5 rows
print("First 5 rows of the dataset:")
print(df.head())

# -------------------------
# 3. Data Exploration
# -------------------------
print("\nDataset Shape:", df.shape)
print("\nDataset Info:")
print(df.info())

print("\nStatistical Summary:")
print(df.describe())

print("\nMissing Values:")
print(df.isnull().sum())

# -------------------------
# 4. Basic Data Analysis
# -------------------------
# Example: Count of unique values in a categorical column
print("\nValue Counts for 'column_name':")
print(df['column_name'].value_counts())

# Example: Mean of a numerical column
print("\nMean of 'numerical_column':", df['numerical_column'].mean())

# -------------------------
# 5. Visualizations
# -------------------------
# Histogram
plt.figure(figsize=(8,5))
plt.hist(df['numerical_column'], bins=20, color='skyblue', edgecolor='black')
plt.title('Distribution of Numerical Column')
plt.xlabel('Values')
plt.ylabel('Frequency')
plt.show()

# Boxplot
plt.figure(figsize=(8,5))
sns.boxplot(x='categorical_column', y='numerical_column', data=df)
plt.title('Boxplot of Numerical Column by Category')
plt.show()

# Correlation Heatmap
plt.figure(figsize=(10,8))
sns.heatmap(df.corr(), annot=True, cmap='coolwarm')
plt.title('Correlation Heatmap')
plt.show()

# -------------------------
# 6. Findings / Observations
# -------------------------
print("\nObservations:")
print("- Check for missing values and handle if necessary.")
print("- Look for trends or patterns in numerical data.")
print("- Examine relationships between variables from visualizations.")
