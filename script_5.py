# Prepare data for machine learning
print("=== DATA PREPARATION FOR ML ===")

# Encode categorical variables
df_ml = df_features.copy()

# One-hot encode categorical variables
categorical_columns = ['city', 'price_category', 'age_category']
df_encoded = pd.get_dummies(df_ml, columns=categorical_columns, prefix=categorical_columns, drop_first=True)

print(f"After encoding, dataset has {len(df_encoded.columns)} columns")

# Select features for modeling (exclude target and intermediate variables)
exclude_columns = ['price_inr_lakhs', 'price_per_sqft']  # price_per_sqft would cause data leakage
feature_columns = [col for col in df_encoded.columns if col not in exclude_columns]

X = df_encoded[feature_columns]
y = df_encoded['price_inr_lakhs']

print(f"\nFeatures selected: {len(X.columns)}")
print(f"Target variable: {y.name}")

# Split the data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

print(f"\nTraining set: {X_train.shape[0]} samples")
print(f"Test set: {X_test.shape[0]} samples")

# Scale numerical features
scaler = StandardScaler()
numerical_features = ['area_sqft', 'bedrooms', 'bathrooms', 'bhk_type', 'property_age', 
                     'floor_number', 'total_floors', 'amenities_score', 'construction_quality',
                     'distance_to_metro', 'distance_to_school', 'distance_to_hospital', 
                     'distance_to_mall', 'floor_ratio', 'total_amenities', 'area_per_room',
                     'avg_distance_score', 'convenience_score', 'luxury_score']

# Only scale features that exist in our dataset
numerical_features = [col for col in numerical_features if col in X.columns]

X_train_scaled = X_train.copy()
X_test_scaled = X_test.copy()

X_train_scaled[numerical_features] = scaler.fit_transform(X_train[numerical_features])
X_test_scaled[numerical_features] = scaler.transform(X_test[numerical_features])

print(f"\nScaled {len(numerical_features)} numerical features")

# Display feature importance preview
print("\nFeature columns in final dataset:")
for i, col in enumerate(X.columns):
    print(f"{i+1:2d}. {col}")
    
print(f"\nTotal features: {len(X.columns)}")
print("Data preparation completed successfully!")