# Feature Importance Analysis for the Best Model
print("=== FEATURE IMPORTANCE ANALYSIS ===")

# Get feature importance from the best model (Gradient Boosting)
feature_importance = pd.DataFrame({
    'feature': X_train_scaled.columns,
    'importance': best_model.feature_importances_
}).sort_values('importance', ascending=False)

print(f"Top 15 Most Important Features for {best_model_name}:")
print("-" * 50)
for i, row in feature_importance.head(15).iterrows():
    print(f"{row.name+1:2d}. {row['feature']:<25} {row['importance']:.4f}")

# Hyperparameter tuning for the best model
print(f"\n=== HYPERPARAMETER OPTIMIZATION FOR {best_model_name.upper()} ===")

# Define parameter grid for Gradient Boosting
param_grid = {
    'n_estimators': [100, 200, 300],
    'max_depth': [6, 8, 10],
    'learning_rate': [0.05, 0.1, 0.2],
    'subsample': [0.8, 0.9, 1.0]
}

# Perform grid search (using a smaller grid for faster execution)
print("Performing hyperparameter tuning...")
gb_optimized = GradientBoostingRegressor(random_state=42)

# Use a smaller grid for demonstration
small_param_grid = {
    'n_estimators': [150, 200],
    'max_depth': [8, 10],
    'learning_rate': [0.1, 0.15]
}

grid_search = GridSearchCV(
    gb_optimized,
    small_param_grid,
    cv=3,
    scoring='r2',
    n_jobs=-1,
    verbose=1
)

grid_search.fit(X_train_scaled, y_train)

# Get the best model
best_optimized_model = grid_search.best_estimator_

print(f"\nBest parameters found:")
print(grid_search.best_params_)

# Evaluate optimized model
y_pred_optimized = best_optimized_model.predict(X_test_scaled)

optimized_mae = mean_absolute_error(y_test, y_pred_optimized)
optimized_rmse = np.sqrt(mean_squared_error(y_test, y_pred_optimized))
optimized_r2 = r2_score(y_test, y_pred_optimized)

print(f"\n=== OPTIMIZED MODEL PERFORMANCE ===")
print(f"Original Gradient Boosting:")
print(f"  Test MAE: ₹{results_df.loc[best_model_name, 'Test MAE']:.2f} lakhs")
print(f"  Test RMSE: ₹{results_df.loc[best_model_name, 'Test RMSE']:.2f} lakhs") 
print(f"  Test R²: {results_df.loc[best_model_name, 'Test R²']:.4f}")

print(f"\nOptimized Gradient Boosting:")
print(f"  Test MAE: ₹{optimized_mae:.2f} lakhs")
print(f"  Test RMSE: ₹{optimized_rmse:.2f} lakhs")
print(f"  Test R²: {optimized_r2:.4f}")

improvement = optimized_r2 - results_df.loc[best_model_name, 'Test R²']
print(f"\nImprovement in R²: {improvement:.4f}")

# Save feature importance
feature_importance.to_csv('feature_importance.csv', index=False)
print("\nFeature importance saved as 'feature_importance.csv'")