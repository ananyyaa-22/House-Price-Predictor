# Model Building and Evaluation
print("=== MODEL BUILDING AND EVALUATION ===")

# Initialize models
models = {
    'Linear Regression': LinearRegression(),
    'Ridge Regression': Ridge(alpha=1.0),
    'Lasso Regression': Lasso(alpha=1.0),
    'Decision Tree': DecisionTreeRegressor(random_state=42, max_depth=15),
    'Random Forest': RandomForestRegressor(n_estimators=100, random_state=42, max_depth=15),
    'Gradient Boosting': GradientBoostingRegressor(n_estimators=100, random_state=42, max_depth=8)
}

# Train and evaluate models
results = {}
predictions = {}

print("Training models...")
for name, model in models.items():
    print(f"\nTraining {name}...")
    
    # Train the model
    model.fit(X_train_scaled, y_train)
    
    # Make predictions
    y_pred_train = model.predict(X_train_scaled)
    y_pred_test = model.predict(X_test_scaled)
    
    # Calculate metrics
    train_mae = mean_absolute_error(y_train, y_pred_train)
    test_mae = mean_absolute_error(y_test, y_pred_test)
    train_rmse = np.sqrt(mean_squared_error(y_train, y_pred_train))
    test_rmse = np.sqrt(mean_squared_error(y_test, y_pred_test))
    train_r2 = r2_score(y_train, y_pred_train)
    test_r2 = r2_score(y_test, y_pred_test)
    
    # Store results
    results[name] = {
        'Train MAE': train_mae,
        'Test MAE': test_mae,
        'Train RMSE': train_rmse,
        'Test RMSE': test_rmse,
        'Train R²': train_r2,
        'Test R²': test_r2
    }
    
    predictions[name] = y_pred_test
    
    print(f"  Test MAE: ₹{test_mae:.2f} lakhs")
    print(f"  Test RMSE: ₹{test_rmse:.2f} lakhs") 
    print(f"  Test R²: {test_r2:.4f}")

# Convert results to DataFrame for better visualization
results_df = pd.DataFrame(results).T
print("\n=== MODEL PERFORMANCE COMPARISON ===")
print(results_df.round(4))

# Find best model based on Test R²
best_model_name = results_df['Test R²'].idxmax()
best_model = models[best_model_name]

print(f"\n🏆 Best Model: {best_model_name}")
print(f"Best Test R²: {results_df.loc[best_model_name, 'Test R²']:.4f}")
print(f"Best Test MAE: ₹{results_df.loc[best_model_name, 'Test MAE']:.2f} lakhs")
print(f"Best Test RMSE: ₹{results_df.loc[best_model_name, 'Test RMSE']:.2f} lakhs")

# Cross-validation for best model
print(f"\n=== CROSS-VALIDATION FOR {best_model_name.upper()} ===")
cv_scores = cross_val_score(best_model, X_train_scaled, y_train, cv=5, scoring='r2')
print(f"Cross-validation R² scores: {cv_scores}")
print(f"Mean CV R²: {cv_scores.mean():.4f} (±{cv_scores.std() * 2:.4f})")

# Save results to CSV
results_df.to_csv('model_performance_results.csv')
print("\nModel performance results saved as 'model_performance_results.csv'")