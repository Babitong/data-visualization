import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.datasets import load_iris

# Set style for better visualizations
plt.style.use('default')
sns.set_palette("husl")

print("=== TASK 1: Load and Explore the Dataset ===\n")

# Load the Iris dataset
iris = load_iris()
df = pd.DataFrame(data=iris.data, columns=iris.feature_names)
df['species'] = iris.target
df['species'] = df['species'].map({0: 'setosa', 1: 'versicolor', 2: 'virginica'})

print("1.1 First 10 rows of the dataset:")
print(df.head(10))
print("\n" + "="*60)

print("\n1.2 Dataset structure and information:")
print(f"Dataset shape: {df.shape}")
print(f"Columns: {list(df.columns)}")
print("\nData types:")
print(df.dtypes)
print("\n" + "="*60)

print("\n1.3 Check for missing values:")
print(df.isnull().sum())
print("\n" + "="*60)

print("\n1.4 Basic dataset info:")
print(df.info())


print("\n=== TASK 2: Basic Data Analysis ===\n")

print("2.1 Basic statistics of numerical columns:")
print(df.describe())
print("\n" + "="*60)

print("\n2.2 Statistics by species:")
species_stats = df.groupby('species').describe()
print(species_stats)
print("\n" + "="*60)

print("\n2.3 Mean values by species:")
species_means = df.groupby('species').mean()
print(species_means)
print("\n" + "="*60)

print("\n2.4 Interesting findings:")
print("\nA) Species with largest sepal length:")
max_sepal = df.groupby('species')['sepal length (cm)'].mean().idxmax()
print(f"   {max_sepal} has the largest average sepal length")

print("\nB) Species with smallest petal width:")
min_petal_width = df.groupby('species')['petal width (cm)'].mean().idxmin()
print(f"   {min_petal_width} has the smallest average petal width")

print("\nC) Correlation between petal length and width:")
correlation = df['petal length (cm)'].corr(df['petal width (cm)'])
print(f"   Strong positive correlation: {correlation:.3f}")


print("\n=== TASK 3: Data Visualization ===\n")

# Create a 2x2 grid of subplots
fig, axes = plt.subplots(2, 2, figsize=(15, 12))
fig.suptitle('Iris Dataset Analysis - Comprehensive Visualizations', fontsize=16, fontweight='bold')

# Visualization 1: Line chart showing trends (using index as pseudo-time)
print("Creating Visualization 1: Line chart (using index as sequence)...")
axes[0, 0].plot(df.index, df['sepal length (cm)'], label='Sepal Length', alpha=0.7)
axes[0, 0].plot(df.index, df['petal length (cm)'], label='Petal Length', alpha=0.7)
axes[0, 0].set_title('1. Measurement Trends Across Samples')
axes[0, 0].set_xlabel('Sample Index')
axes[0, 0].set_ylabel('Length (cm)')
axes[0, 0].legend()
axes[0, 0].grid(True, alpha=0.3)

# Visualization 2: Bar chart - average measurements by species
print("Creating Visualization 2: Bar chart (averages by species)...")
species_means = df.groupby('species').mean()
x = np.arange(len(species_means.index))
width = 0.2

axes[0, 1].bar(x - width, species_means['sepal length (cm)'], width, label='Sepal Length', alpha=0.8)
axes[0, 1].bar(x, species_means['sepal width (cm)'], width, label='Sepal Width', alpha=0.8)
axes[0, 1].bar(x + width, species_means['petal length (cm)'], width, label='Petal Length', alpha=0.8)
axes[0, 1].set_title('2. Average Measurements by Species')
axes[0, 1].set_xlabel('Species')
axes[0, 1].set_ylabel('Measurement (cm)')
axes[0, 1].set_xticks(x)
axes[0, 1].set_xticklabels(species_means.index)
axes[0, 1].legend()
axes[0, 1].grid(True, alpha=0.3)

# Visualization 3: Histogram - distribution of sepal length
print("Creating Visualization 3: Histogram (sepal length distribution)...")
axes[1, 0].hist(df['sepal length (cm)'], bins=15, alpha=0.7, color='skyblue', edgecolor='black')
axes[1, 0].set_title('3. Distribution of Sepal Length')
axes[1, 0].set_xlabel('Sepal Length (cm)')
axes[1, 0].set_ylabel('Frequency')
axes[1, 0].grid(True, alpha=0.3)

# Add vertical lines for mean and median
mean_sepal = df['sepal length (cm)'].mean()
median_sepal = df['sepal length (cm)'].median()
axes[1, 0].axvline(mean_sepal, color='red', linestyle='--', label=f'Mean: {mean_sepal:.2f}cm')
axes[1, 0].axvline(median_sepal, color='green', linestyle='--', label=f'Median: {median_sepal:.2f}cm')
axes[1, 0].legend()

# Visualization 4: Scatter plot - sepal length vs petal length colored by species
print("Creating Visualization 4: Scatter plot (sepal vs petal length)...")
colors = {'setosa': 'red', 'versicolor': 'blue', 'virginica': 'green'}
for species in df['species'].unique():
    species_data = df[df['species'] == species]
    axes[1, 1].scatter(species_data['sepal length (cm)'], 
                      species_data['petal length (cm)'], 
                      label=species, 
                      alpha=0.7,
                      s=60)

axes[1, 1].set_title('4. Sepal Length vs Petal Length by Species')
axes[1, 1].set_xlabel('Sepal Length (cm)')
axes[1, 1].set_ylabel('Petal Length (cm)')
axes[1, 1].legend()
axes[1, 1].grid(True, alpha=0.3)

# Add correlation coefficient to scatter plot
corr = df['sepal length (cm)'].corr(df['petal length (cm)'])
axes[1, 1].text(0.05, 0.95, f'Correlation: {corr:.3f}', 
               transform=axes[1, 1].transAxes, 
               bbox=dict(boxstyle="round,pad=0.3", facecolor="white", alpha=0.8))

plt.tight_layout()
plt.show()

print("✓ All visualizations completed successfully!")
print("\n" + "="*60)



# Bonus: Additional comprehensive visualizations
print("\n=== BONUS: Additional Advanced Visualizations ===\n")

# Create a larger figure for advanced plots
plt.figure(figsize=(16, 10))

# Subplot 1: Box plots by species
plt.subplot(2, 3, 1)
df.boxplot(column=['sepal length (cm)', 'sepal width (cm)', 
                   'petal length (cm)', 'petal width (cm)'], 
          by='species', grid=False)
plt.title('Measurement Distributions by Species')
plt.suptitle('')  # Remove automatic title
plt.xticks(rotation=45)

# Subplot 2: Correlation heatmap
plt.subplot(2, 3, 2)
numeric_df = df.select_dtypes(include=[np.number])
correlation_matrix = numeric_df.corr()
sns.heatmap(correlation_matrix, annot=True, cmap='coolwarm', center=0)
plt.title('Correlation Heatmap')

# Subplot 3: Violin plots
plt.subplot(2, 3, 3)
sns.violinplot(x='species', y='petal length (cm)', data=df, inner='quartile')
plt.title('Petal Length Distribution by Species')
plt.xticks(rotation=45)

# Subplot 4: Pairplot (simplified version)
plt.subplot(2, 3, 4)
sns.scatterplot(data=df, x='sepal width (cm)', y='petal width (cm)', hue='species')
plt.title('Sepal Width vs Petal Width')

# Subplot 5: Cumulative distribution
plt.subplot(2, 3, 5)
for species in df['species'].unique():
    species_data = df[df['species'] == species]
    plt.hist(species_data['sepal length (cm)'], bins=20, alpha=0.5, 
             label=species, density=True, cumulative=True)
plt.title('Cumulative Distribution of Sepal Length')
plt.xlabel('Sepal Length (cm)')
plt.ylabel('Cumulative Probability')
plt.legend()

# Subplot 6: 3D scatter plot projection
plt.subplot(2, 3, 6)
scatter = plt.scatter(df['sepal length (cm)'], df['petal length (cm)'], 
                     c=df['petal width (cm)'], s=df['sepal width (cm)']*20, 
                     alpha=0.6, cmap='viridis')
plt.colorbar(scatter, label='Petal Width (cm)')
plt.title('Multi-dimensional Relationship\n(Size: Sepal Width, Color: Petal Width)')
plt.xlabel('Sepal Length (cm)')
plt.ylabel('Petal Length (cm)')

plt.tight_layout()
plt.show()

print("✓ Advanced visualizations completed!")