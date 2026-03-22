# Exploratory Data Analysis
print("=== EXPLORATORY DATA ANALYSIS ===")
print("\nDataset Statistics:")
print(df.describe())

print("\nTarget Variable (Price) Statistics:")
print(f"Mean Price: ₹{df['price_inr_lakhs'].mean():.2f} lakhs")
print(f"Median Price: ₹{df['price_inr_lakhs'].median():.2f} lakhs") 
print(f"Price Range: ₹{df['price_inr_lakhs'].min():.2f} - ₹{df['price_inr_lakhs'].max():.2f} lakhs")

print("\nCity-wise Price Distribution:")
city_stats = df.groupby('city')['price_inr_lakhs'].agg(['count', 'mean', 'median', 'std']).round(2)
print(city_stats)

print("\nBHK-wise Price Distribution:")
bhk_stats = df.groupby('bhk_type')['price_inr_lakhs'].agg(['count', 'mean', 'median']).round(2)
print(bhk_stats)

print("\nCorrelation Analysis:")
# Select numeric columns for correlation
numeric_cols = df.select_dtypes(include=[np.number]).columns
correlation_matrix = df[numeric_cols].corr()

# Top correlations with price
price_correlations = correlation_matrix['price_inr_lakhs'].sort_values(ascending=False)
print("\nTop features correlated with price:")
print(price_correlations.head(10))

print("\n=== DATA PREPROCESSING ===")

# Check for missing values
print("Missing values:")
print(df.isnull().sum())

# Check for outliers using IQR method
def detect_outliers(df, column):
    Q1 = df[column].quantile(0.25)
    Q3 = df[column].quantile(0.75)
    IQR = Q3 - Q1
    lower_bound = Q1 - 1.5 * IQR
    upper_bound = Q3 + 1.5 * IQR
    outliers = df[(df[column] < lower_bound) | (df[column] > upper_bound)]
    return outliers

price_outliers = detect_outliers(df, 'price_inr_lakhs')
print(f"\nPrice outliers detected: {len(price_outliers)} ({len(price_outliers)/len(df)*100:.2f}%)")

area_outliers = detect_outliers(df, 'area_sqft')
print(f"Area outliers detected: {len(area_outliers)} ({len(area_outliers)/len(df)*100:.2f}%)")

# Save the dataset to CSV for later use
df.to_csv('lt_realty_housing_dataset.csv', index=False)
print("\nDataset saved as 'lt_realty_housing_dataset.csv'")