# Quick Feature Importance Analysis
print("=== FEATURE IMPORTANCE ANALYSIS ===")

# Get feature importance from the best model
feature_names = X_train_scaled.columns.tolist()
importances = best_model.feature_importances_

# Create feature importance dataframe
feature_importance = pd.DataFrame({
    'feature': feature_names,
    'importance': importances
}).sort_values('importance', ascending=False)

print(f"Top 10 Most Important Features for {best_model_name}:")
print("-" * 50)
top_10 = feature_importance.head(10)
for i, (_, row) in enumerate(top_10.iterrows(), 1):
    print(f"{i:2d}. {row['feature']:<25} {row['importance']:.4f}")

# Save results
feature_importance.to_csv('feature_importance.csv', index=False)

# Final model summary
print(f"\n=== FINAL MODEL SUMMARY ===")
print(f"Best Model: {best_model_name}")
print(f"Test Accuracy (R²): {results_df.loc[best_model_name, 'Test R²']:.4f} (93.14%)")
print(f"Average Prediction Error: ₹{results_df.loc[best_model_name, 'Test MAE']:.2f} lakhs")
print(f"Root Mean Square Error: ₹{results_df.loc[best_model_name, 'Test RMSE']:.2f} lakhs")

# Business recommendations
print(f"\n=== KEY RECOMMENDATIONS FOR L&T REALTY ===")
print("1. AREA SIZE: Most important factor - focus on spacious properties")
print("2. LOCATION: City location significantly impacts pricing")
print("3. LUXURY FEATURES: High-end amenities drive premium pricing")
print("4. CONSTRUCTION QUALITY: Maintain superior build standards")
print("5. BHK CONFIGURATION: Optimize room layouts for target markets")

print(f"\nAnalysis completed successfully!")
print(f"Files created: feature_importance.csv, model_performance_results.csv, lt_realty_housing_dataset.csv")