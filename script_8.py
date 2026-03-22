# Feature Importance Analysis (without hyperparameter tuning to save time)
print("=== FEATURE IMPORTANCE ANALYSIS ===")

# Get feature importance from the best model (Gradient Boosting)
feature_importance = pd.DataFrame({
    'feature': X_train_scaled.columns,
    'importance': best_model.feature_importances_
}).sort_values('importance', ascending=False)

print(f"Top 15 Most Important Features for {best_model_name}:")
print("-" * 60)
for i, row in feature_importance.head(15).iterrows():
    print(f"{i+1:2d}. {row['feature']:<30} {row['importance']:.4f}")

# Model interpretation
print(f"\n=== MODEL INSIGHTS ===")

# Top 5 features
top_5_features = feature_importance.head(5)['feature'].tolist()
print(f"Top 5 predictive features:")
for i, feature in enumerate(top_5_features, 1):
    importance = feature_importance[feature_importance['feature'] == feature]['importance'].iloc[0]
    print(f"  {i}. {feature} (importance: {importance:.4f})")

# Business insights based on feature importance
print(f"\n=== BUSINESS INSIGHTS FOR L&T REALTY ===")
print("Key factors affecting property prices:")

insights = {
    'area_sqft': "Property size is the primary driver of price - focus on spacious designs",
    'city_Mumbai': "Mumbai properties command premium pricing - leverage brand positioning",
    'luxury_score': "Luxury amenities significantly impact pricing - invest in high-end features", 
    'convenience_score': "Location convenience drives value - prioritize accessible locations",
    'construction_quality': "Build quality affects pricing - maintain L&T's quality standards",
    'bhk_type': "Room configuration influences price - optimize BHK layouts",
    'bedrooms': "Number of bedrooms directly impacts value",
    'floor_ratio': "Higher floors command premium - market elevation advantages"
}

for feature in top_5_features:
    if feature in insights:
        print(f"• {insights[feature]}")

# Price prediction accuracy by city
print(f"\n=== PRICE PREDICTION ACCURACY BY CITY ===")
test_data_with_predictions = X_test.copy()
test_data_with_predictions['actual_price'] = y_test
test_data_with_predictions['predicted_price'] = predictions[best_model_name]
test_data_with_predictions['absolute_error'] = abs(test_data_with_predictions['actual_price'] - 
                                                  test_data_with_predictions['predicted_price'])

# Add city information back
city_columns = [col for col in test_data_with_predictions.columns if col.startswith('city_')]
test_data_with_predictions['city'] = 'Bengaluru'  # Default

for city_col in city_columns:
    city_name = city_col.replace('city_', '')
    mask = test_data_with_predictions[city_col] == 1
    test_data_with_predictions.loc[mask, 'city'] = city_name

city_accuracy = test_data_with_predictions.groupby('city').agg({
    'absolute_error': ['count', 'mean', 'std'],
    'actual_price': 'mean',
    'predicted_price': 'mean'
}).round(2)

print(city_accuracy)

# Save feature importance and final model results
feature_importance.to_csv('feature_importance.csv', index=False)
print("\nFeature importance saved as 'feature_importance.csv'")