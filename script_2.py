# Create a comprehensive synthetic dataset for L&T Realty properties
# Based on research, L&T Realty operates in Mumbai, Navi Mumbai, NCR, Bengaluru, Hyderabad, Chennai

def generate_lt_realty_dataset(n_samples=5000):
    """
    Generate synthetic L&T Realty house price dataset with realistic features
    """
    
    # Define L&T Realty operational cities and their average price ranges (INR per sq ft)
    cities = {
        'Mumbai': {'base_price': 12600, 'multiplier': 1.5},
        'Navi Mumbai': {'base_price': 9500, 'multiplier': 1.2},
        'Delhi NCR': {'base_price': 8105, 'multiplier': 1.3},
        'Bengaluru': {'base_price': 7536, 'multiplier': 1.1},
        'Hyderabad': {'base_price': 7053, 'multiplier': 1.0},
        'Chennai': {'base_price': 7173, 'multiplier': 1.05},
        'Pune': {'base_price': 7108, 'multiplier': 1.08}
    }
    
    # Generate basic features
    data = []
    
    for i in range(n_samples):
        # Location features
        city = np.random.choice(list(cities.keys()), p=[0.25, 0.15, 0.20, 0.15, 0.10, 0.10, 0.05])
        
        # Property size (square feet) - L&T offers 1-4 BHK typically
        bhk = np.random.choice([1, 2, 3, 4], p=[0.15, 0.35, 0.35, 0.15])
        
        # Base area by BHK type
        base_areas = {1: 450, 2: 750, 3: 1100, 4: 1500}
        area = base_areas[bhk] + np.random.normal(0, 100)
        area = max(300, area)  # Minimum area
        
        # Number of rooms
        bedrooms = bhk
        bathrooms = max(1, bhk - 1) + np.random.choice([0, 1], p=[0.7, 0.3])
        
        # Property age (L&T Realty established 2011, so max age ~13 years)
        property_age = np.random.randint(0, 14)
        
        # Floor number and total floors
        total_floors = np.random.randint(10, 40)  # L&T builds high-rises
        floor_number = np.random.randint(1, total_floors + 1)
        
        # Amenities (L&T known for premium amenities)
        amenities_score = np.random.randint(6, 11)  # Scale 1-10, L&T typically high
        
        # Premium features
        has_parking = np.random.choice([0, 1], p=[0.1, 0.9])  # 90% have parking
        has_gym = np.random.choice([0, 1], p=[0.3, 0.7])
        has_pool = np.random.choice([0, 1], p=[0.4, 0.6])
        has_security = np.random.choice([0, 1], p=[0.05, 0.95])  # 95% have security
        
        # Construction quality (L&T known for quality)
        construction_quality = np.random.choice([7, 8, 9, 10], p=[0.1, 0.3, 0.4, 0.2])
        
        # Distance to amenities (km)
        distance_to_metro = np.random.exponential(2) + 0.5
        distance_to_school = np.random.exponential(1) + 0.2
        distance_to_hospital = np.random.exponential(1.5) + 0.3
        distance_to_mall = np.random.exponential(3) + 0.5
        
        # Market factors
        is_new_launch = np.random.choice([0, 1], p=[0.8, 0.2])
        is_ready_to_move = np.random.choice([0, 1], p=[0.3, 0.7])
        
        # Calculate price based on multiple factors
        base_price_per_sqft = cities[city]['base_price']
        
        # Price adjustments
        price_multiplier = 1.0
        
        # City premium
        price_multiplier *= cities[city]['multiplier']
        
        # Floor premium (higher floors command premium)
        floor_ratio = floor_number / total_floors
        if floor_ratio > 0.7:  # Top floors
            price_multiplier *= 1.15
        elif floor_ratio < 0.3:  # Lower floors
            price_multiplier *= 0.95
            
        # Age depreciation
        price_multiplier *= (1 - (property_age * 0.02))
        
        # Amenities premium
        price_multiplier *= (1 + (amenities_score - 5) * 0.05)
        
        # Construction quality premium
        price_multiplier *= (1 + (construction_quality - 7) * 0.08)
        
        # Parking premium
        if has_parking:
            price_multiplier *= 1.05
            
        # Distance penalties
        price_multiplier *= (1 - (distance_to_metro - 1) * 0.02)  # Metro proximity important
        
        # New launch premium
        if is_new_launch:
            price_multiplier *= 1.08
            
        # Ready to move premium
        if is_ready_to_move:
            price_multiplier *= 1.03
        
        # Calculate final price
        price_per_sqft = base_price_per_sqft * price_multiplier
        total_price = area * price_per_sqft
        
        # Add some random noise
        total_price *= np.random.normal(1, 0.1)
        total_price = max(total_price, 100000)  # Minimum price
        
        # Create record
        record = {
            'city': city,
            'area_sqft': round(area, 2),
            'bedrooms': bedrooms,
            'bathrooms': bathrooms,
            'bhk_type': bhk,
            'property_age': property_age,
            'floor_number': floor_number,
            'total_floors': total_floors,
            'amenities_score': amenities_score,
            'construction_quality': construction_quality,
            'has_parking': has_parking,
            'has_gym': has_gym,
            'has_pool': has_pool,
            'has_security': has_security,
            'distance_to_metro': round(distance_to_metro, 2),
            'distance_to_school': round(distance_to_school, 2),
            'distance_to_hospital': round(distance_to_hospital, 2),
            'distance_to_mall': round(distance_to_mall, 2),
            'is_new_launch': is_new_launch,
            'is_ready_to_move': is_ready_to_move,
            'price_per_sqft': round(price_per_sqft, 2),
            'price_inr_lakhs': round(total_price / 100000, 2)  # Convert to lakhs
        }
        
        data.append(record)
    
    return pd.DataFrame(data)

# Generate the dataset
print("Generating synthetic L&T Realty property dataset...")
df = generate_lt_realty_dataset(5000)

print(f"Dataset created with {len(df)} samples and {len(df.columns)} features")
print("\nDataset Info:")
print(df.info())
print("\nFirst few rows:")
print(df.head())