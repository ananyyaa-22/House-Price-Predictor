# Feature Engineering
print("=== FEATURE ENGINEERING ===")

# Create additional features that might improve model performance
df_features = df.copy()

# 1. Price per sqft category
df_features['price_category'] = pd.cut(df_features['price_per_sqft'], 
                                     bins=[0, 8000, 12000, 16000, float('inf')], 
                                     labels=['Budget', 'Mid-range', 'Premium', 'Luxury'])

# 2. Floor ratio (relative position in building)
df_features['floor_ratio'] = df_features['floor_number'] / df_features['total_floors']

# 3. Age category
df_features['age_category'] = pd.cut(df_features['property_age'], 
                                   bins=[-1, 2, 5, 10, 15], 
                                   labels=['New', 'Recent', 'Moderate', 'Old'])

# 4. Total amenities count
df_features['total_amenities'] = (df_features['has_parking'] + 
                                df_features['has_gym'] + 
                                df_features['has_pool'] + 
                                df_features['has_security'])

# 5. Area per room ratio
df_features['area_per_room'] = df_features['area_sqft'] / df_features['bedrooms']

# 6. Distance to amenities score (lower is better)
df_features['avg_distance_score'] = (df_features['distance_to_metro'] + 
                                   df_features['distance_to_school'] + 
                                   df_features['distance_to_hospital'] + 
                                   df_features['distance_to_mall']) / 4

# 7. Convenience score (combination of amenities and location)
df_features['convenience_score'] = (df_features['amenities_score'] + 
                                  df_features['total_amenities'] * 2) - df_features['avg_distance_score']

# 8. Luxury score
df_features['luxury_score'] = (df_features['construction_quality'] + 
                             df_features['amenities_score'] + 
                             df_features['floor_ratio'] * 10) / 3

print("New features created:")
print("- price_category")
print("- floor_ratio") 
print("- age_category")
print("- total_amenities")
print("- area_per_room")
print("- avg_distance_score") 
print("- convenience_score")
print("- luxury_score")

print(f"\nDataset now has {len(df_features.columns)} columns")

# Display some statistics of new features
print("\nNew Feature Statistics:")
print(df_features[['floor_ratio', 'total_amenities', 'area_per_room', 
                  'avg_distance_score', 'convenience_score', 'luxury_score']].describe())