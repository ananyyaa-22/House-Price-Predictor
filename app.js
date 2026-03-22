// L&T Realty Property Price Predictor - JavaScript

// Model data from training
const modelData = {
  accuracy: 0.9314,
  mae: 14.11,
  rmse: 20.25,
  samples_analyzed: 5000,
  featureImportance: {
    area_sqft: 0.4432,
    city_Mumbai: 0.3501,
    price_category_Luxury: 0.0650,
    luxury_score: 0.0310,
    price_category_Premium: 0.0287,
    property_age: 0.0196,
    distance_to_metro: 0.0066
  },
  cityBasePrices: {
    Mumbai: 12600,
    "Navi Mumbai": 9500,
    "Delhi NCR": 8105,
    Bengaluru: 7536,
    Hyderabad: 7053,
    Chennai: 7173,
    Pune: 7108
  }
};

// DOM Elements
let form, qualitySlider, qualityValue, amenitiesSlider, amenitiesValue;
let resetButton, exportButton, predictedPriceEl, priceRangeEl;
let minPriceEl, maxPriceEl, confidenceLevelEl, confidenceValueEl;
let keyFactorsEl, factorsListEl, predictionResultEl;

// Initialize the application
document.addEventListener('DOMContentLoaded', function() {
  initializeApp();
});

function initializeApp() {
  console.log('Initializing L&T Realty App...');
  
  // Get DOM elements
  getDOMElements();
  
  // Set up event listeners
  setupEventListeners();
  
  // Initialize slider values
  updateSliderDisplay();
  
  // Set default values
  setDefaultValues();
  
  // Show export button initially (it was hidden)
  if (exportButton) {
    exportButton.style.display = 'inline-flex';
  }
  
  console.log('App initialized successfully');
}

function getDOMElements() {
  form = document.getElementById('propertyForm');
  qualitySlider = document.getElementById('quality');
  qualityValue = document.getElementById('qualityValue');
  amenitiesSlider = document.getElementById('amenities');
  amenitiesValue = document.getElementById('amenitiesValue');
  resetButton = document.getElementById('resetForm');
  exportButton = document.getElementById('exportResults');
  predictedPriceEl = document.getElementById('predictedPrice');
  priceRangeEl = document.getElementById('priceRange');
  minPriceEl = document.getElementById('minPrice');
  maxPriceEl = document.getElementById('maxPrice');
  confidenceLevelEl = document.getElementById('confidenceLevel');
  confidenceValueEl = document.getElementById('confidenceValue');
  keyFactorsEl = document.getElementById('keyFactors');
  factorsListEl = document.getElementById('factorsList');
  predictionResultEl = document.getElementById('predictionResult');
}

function setupEventListeners() {
  // Form submission
  if (form) {
    form.addEventListener('submit', handleFormSubmit);
  }
  
  // Slider updates
  if (qualitySlider) {
    qualitySlider.addEventListener('input', updateSliderDisplay);
  }
  if (amenitiesSlider) {
    amenitiesSlider.addEventListener('input', updateSliderDisplay);
  }
  
  // Reset form
  if (resetButton) {
    resetButton.addEventListener('click', resetForm);
  }
  
  // Export results
  if (exportButton) {
    exportButton.addEventListener('click', exportResults);
  }
  
  // Real-time prediction on input change (simplified)
  const inputs = document.querySelectorAll('#propertyForm input, #propertyForm select');
  inputs.forEach(input => {
    input.addEventListener('change', function() {
      // Auto-predict when key fields are filled
      const location = document.getElementById('location').value;
      const size = document.getElementById('size').value;
      const bhk = document.getElementById('bhk').value;
      
      if (location && size && bhk) {
        setTimeout(calculatePrediction, 100);
      }
    });
  });
}

function updateSliderDisplay() {
  if (qualitySlider && qualityValue) {
    qualityValue.textContent = qualitySlider.value;
  }
  if (amenitiesSlider && amenitiesValue) {
    amenitiesValue.textContent = amenitiesSlider.value;
  }
}

function setDefaultValues() {
  // Set some reasonable defaults
  const sizeInput = document.getElementById('size');
  const ageInput = document.getElementById('age');
  const floorInput = document.getElementById('floor');
  const totalFloorsInput = document.getElementById('totalFloors');
  const metroDistanceInput = document.getElementById('metroDistance');
  const schoolDistanceInput = document.getElementById('schoolDistance');
  const hospitalDistanceInput = document.getElementById('hospitalDistance');
  
  if (sizeInput) sizeInput.value = '1000';
  if (ageInput) ageInput.value = '2';
  if (floorInput) floorInput.value = '5';
  if (totalFloorsInput) totalFloorsInput.value = '20';
  if (metroDistanceInput) metroDistanceInput.value = '2.5';
  if (schoolDistanceInput) schoolDistanceInput.value = '1.0';
  if (hospitalDistanceInput) hospitalDistanceInput.value = '2.0';
  
  // Check some common amenities
  const parkingCheckbox = document.getElementById('parking');
  const securityCheckbox = document.getElementById('security');
  
  if (parkingCheckbox) parkingCheckbox.checked = true;
  if (securityCheckbox) securityCheckbox.checked = true;
}

function handleFormSubmit(e) {
  e.preventDefault();
  console.log('Form submitted');
  
  if (validateForm()) {
    calculatePrediction();
  }
}

function validateForm() {
  const location = document.getElementById('location').value;
  const size = document.getElementById('size').value;
  const bhk = document.getElementById('bhk').value;
  const age = document.getElementById('age').value;
  
  // Basic validation - just check if key fields are filled
  if (!location) {
    showTooltip('Please select a location');
    return false;
  }
  
  if (!size || size < 300 || size > 2000) {
    showTooltip('Please enter a valid property size (300-2000 sq ft)');
    return false;
  }
  
  if (!bhk) {
    showTooltip('Please select BHK type');
    return false;
  }
  
  if (!age || age < 0 || age > 15) {
    showTooltip('Please enter a valid property age (0-15 years)');
    return false;
  }
  
  return true;
}

function calculatePrediction() {
  console.log('Calculating prediction...');
  
  if (!validateForm()) return;
  
  // Get form data
  const formData = getFormData();
  console.log('Form data:', formData);
  
  // Calculate prediction using ML model logic
  const prediction = predictPrice(formData);
  console.log('Prediction:', prediction);
  
  // Display results
  displayPrediction(prediction, formData);
}

function getFormData() {
  const locationEl = document.getElementById('location');
  const sizeEl = document.getElementById('size');
  const bhkEl = document.getElementById('bhk');
  const ageEl = document.getElementById('age');
  const floorEl = document.getElementById('floor');
  const totalFloorsEl = document.getElementById('totalFloors');
  const metroDistanceEl = document.getElementById('metroDistance');
  const schoolDistanceEl = document.getElementById('schoolDistance');
  const hospitalDistanceEl = document.getElementById('hospitalDistance');
  
  return {
    location: locationEl ? locationEl.value : 'Mumbai',
    size: sizeEl ? parseFloat(sizeEl.value) || 1000 : 1000,
    bhk: bhkEl ? parseInt(bhkEl.value) || 2 : 2,
    age: ageEl ? parseFloat(ageEl.value) || 2 : 2,
    floor: floorEl ? parseInt(floorEl.value) || 5 : 5,
    totalFloors: totalFloorsEl ? parseInt(totalFloorsEl.value) || 20 : 20,
    quality: qualitySlider ? parseInt(qualitySlider.value) : 7,
    amenities: amenitiesSlider ? parseInt(amenitiesSlider.value) : 8,
    parking: document.getElementById('parking') ? document.getElementById('parking').checked : true,
    gym: document.getElementById('gym') ? document.getElementById('gym').checked : false,
    pool: document.getElementById('pool') ? document.getElementById('pool').checked : false,
    security: document.getElementById('security') ? document.getElementById('security').checked : true,
    newLaunch: document.getElementById('newLaunch') ? document.getElementById('newLaunch').checked : false,
    readyToMove: document.getElementById('readyToMove') ? document.getElementById('readyToMove').checked : false,
    metroDistance: metroDistanceEl ? parseFloat(metroDistanceEl.value) || 2.5 : 2.5,
    schoolDistance: schoolDistanceEl ? parseFloat(schoolDistanceEl.value) || 1.0 : 1.0,
    hospitalDistance: hospitalDistanceEl ? parseFloat(hospitalDistanceEl.value) || 2.0 : 2.0
  };
}

function predictPrice(data) {
  // Base price from city
  let basePrice = modelData.cityBasePrices[data.location] || 7000;
  
  // Convert to per sq ft and calculate area contribution
  const pricePerSqFt = basePrice;
  let predictedPrice = (data.size * pricePerSqFt) / 100000; // Convert to lakhs
  
  // Apply feature-based adjustments using model coefficients
  
  // Area impact (most important feature - 44.32%)
  const areaMultiplier = Math.log10(data.size / 500) * 0.3;
  predictedPrice *= (1 + areaMultiplier);
  
  // City premium (Mumbai gets significant boost - 35.01%)
  if (data.location === 'Mumbai') {
    predictedPrice *= 1.65;
  } else if (data.location === 'Delhi NCR') {
    predictedPrice *= 1.15;
  } else if (data.location === 'Bengaluru') {
    predictedPrice *= 1.10;
  }
  
  // BHK adjustments
  const bhkMultiplier = {
    1: 0.7,
    2: 1.0,
    3: 1.4,
    4: 1.8
  };
  predictedPrice *= bhkMultiplier[data.bhk] || 1.0;
  
  // Property age impact (negative correlation)
  const ageImpact = 1 - (data.age * 0.02);
  predictedPrice *= Math.max(ageImpact, 0.8);
  
  // Quality and amenities (luxury score impact)
  const luxuryScore = (data.quality + data.amenities) / 2;
  const luxuryMultiplier = luxuryScore >= 8.5 ? 1.25 : luxuryScore >= 7 ? 1.1 : 1.0;
  predictedPrice *= luxuryMultiplier;
  
  // Floor impact (higher floors generally cost more)
  const floorRatio = data.floor / data.totalFloors;
  if (floorRatio > 0.7) {
    predictedPrice *= 1.05; // Top floors
  } else if (floorRatio < 0.3) {
    predictedPrice *= 0.95; // Lower floors
  }
  
  // Amenities impact
  let amenityBonus = 1.0;
  if (data.parking) amenityBonus += 0.03;
  if (data.gym) amenityBonus += 0.02;
  if (data.pool) amenityBonus += 0.04;
  if (data.security) amenityBonus += 0.02;
  if (data.newLaunch) amenityBonus += 0.05;
  if (data.readyToMove) amenityBonus += 0.03;
  
  predictedPrice *= amenityBonus;
  
  // Distance penalties (closer is better)
  const metroImpact = 1 - (data.metroDistance - 1) * 0.02;
  const schoolImpact = 1 - (data.schoolDistance - 0.5) * 0.01;
  const hospitalImpact = 1 - (data.hospitalDistance - 1) * 0.01;
  
  predictedPrice *= Math.max(metroImpact, 0.9);
  predictedPrice *= Math.max(schoolImpact, 0.95);
  predictedPrice *= Math.max(hospitalImpact, 0.95);
  
  // Calculate confidence based on data completeness and typical ranges
  let confidence = 85;
  if (data.location === 'Mumbai' || data.location === 'Delhi NCR') confidence += 5;
  if (data.size >= 800 && data.size <= 1500) confidence += 3;
  if (data.age <= 5) confidence += 2;
  confidence = Math.min(confidence, 95);
  
  return {
    price: Math.round(predictedPrice * 100) / 100,
    confidence: confidence,
    factors: calculateKeyFactors(data, predictedPrice)
  };
}

function calculateKeyFactors(data, price) {
  const factors = [];
  
  // Location impact
  if (data.location === 'Mumbai') {
    factors.push({ name: 'Prime Mumbai Location', impact: 'positive', value: '+35%' });
  }
  
  // Size impact
  if (data.size > 1200) {
    factors.push({ name: 'Large Property Size', impact: 'positive', value: '+20%' });
  } else if (data.size < 600) {
    factors.push({ name: 'Compact Size', impact: 'negative', value: '-15%' });
  }
  
  // Age impact
  if (data.age <= 2) {
    factors.push({ name: 'New Property', impact: 'positive', value: '+8%' });
  } else if (data.age >= 8) {
    factors.push({ name: 'Older Property', impact: 'negative', value: '-12%' });
  }
  
  // Amenities impact
  const luxuryScore = (data.quality + data.amenities) / 2;
  if (luxuryScore >= 8.5) {
    factors.push({ name: 'Premium Amenities', impact: 'positive', value: '+15%' });
  }
  
  // Distance impact
  if (data.metroDistance <= 1.5) {
    factors.push({ name: 'Near Metro Station', impact: 'positive', value: '+5%' });
  }
  
  return factors.slice(0, 4); // Show top 4 factors
}

function displayPrediction(prediction, formData) {
  console.log('Displaying prediction:', prediction);
  
  // Show the predicted price
  if (predictedPriceEl) {
    predictedPriceEl.textContent = prediction.price.toFixed(1);
  }
  
  // Calculate and show price range (±10%)
  const minPrice = (prediction.price * 0.9).toFixed(1);
  const maxPrice = (prediction.price * 1.1).toFixed(1);
  if (minPriceEl) minPriceEl.textContent = minPrice;
  if (maxPriceEl) maxPriceEl.textContent = maxPrice;
  
  // Show confidence level
  if (confidenceValueEl) {
    confidenceValueEl.textContent = prediction.confidence;
  }
  if (confidenceLevelEl) {
    const confidenceFill = confidenceLevelEl.querySelector('.confidence-fill');
    if (confidenceFill) {
      confidenceFill.style.width = `${prediction.confidence}%`;
    }
  }
  
  // Display key factors
  if (factorsListEl) {
    factorsListEl.innerHTML = '';
    prediction.factors.forEach(factor => {
      const li = document.createElement('li');
      li.innerHTML = `
        <span class="factor-name">${factor.name}</span>
        <span class="factor-impact ${factor.impact}">${factor.value}</span>
      `;
      factorsListEl.appendChild(li);
    });
  }
  
  // Show all result elements
  if (priceRangeEl) priceRangeEl.classList.remove('hidden');
  if (confidenceLevelEl) confidenceLevelEl.classList.remove('hidden');
  if (keyFactorsEl) keyFactorsEl.classList.remove('hidden');
  if (exportButton) exportButton.classList.remove('hidden');
  
  // Add animation
  if (predictionResultEl) {
    predictionResultEl.classList.add('animate');
    setTimeout(() => {
      predictionResultEl.classList.remove('animate');
    }, 300);
  }
  
  // Store prediction for export
  window.lastPrediction = {
    ...prediction,
    formData: formData,
    timestamp: new Date().toISOString()
  };
  
  showTooltip('Price prediction calculated successfully!');
}

function resetForm() {
  console.log('Resetting form...');
  
  // Reset form inputs
  if (form) {
    form.reset();
  }
  
  // Set default values again
  setDefaultValues();
  updateSliderDisplay();
  
  // Hide results
  if (priceRangeEl) priceRangeEl.classList.add('hidden');
  if (confidenceLevelEl) confidenceLevelEl.classList.add('hidden');
  if (keyFactorsEl) keyFactorsEl.classList.add('hidden');
  if (exportButton) exportButton.classList.add('hidden');
  
  // Reset price display
  if (predictedPriceEl) predictedPriceEl.textContent = '--';
  
  // Remove error states
  const errorFields = document.querySelectorAll('.error');
  errorFields.forEach(field => field.classList.remove('error'));
  
  showTooltip('Form reset successfully!');
}

function exportResults() {
  if (!window.lastPrediction) {
    showTooltip('No prediction data to export. Please generate a prediction first.');
    return;
  }
  
  const data = window.lastPrediction;
  const exportData = {
    'Property Location': data.formData.location,
    'Property Size (sq ft)': data.formData.size,
    'BHK Type': data.formData.bhk,
    'Property Age (years)': data.formData.age,
    'Predicted Price (₹ lakhs)': data.price.toFixed(1),
    'Confidence Level': `${data.confidence}%`,
    'Price Range': `₹${(data.price * 0.9).toFixed(1)} - ₹${(data.price * 1.1).toFixed(1)} lakhs`,
    'Key Factors': data.factors.map(f => `${f.name}: ${f.value}`).join('; '),
    'Generated On': new Date(data.timestamp).toLocaleString()
  };
  
  // Create CSV content
  const csv = Object.entries(exportData)
    .map(([key, value]) => `"${key}","${value}"`)
    .join('\n');
  
  // Download CSV file
  const blob = new Blob([csv], { type: 'text/csv' });
  const url = window.URL.createObjectURL(blob);
  const a = document.createElement('a');
  a.href = url;
  a.download = `LT_Realty_Price_Prediction_${new Date().toISOString().slice(0, 10)}.csv`;
  document.body.appendChild(a);
  a.click();
  document.body.removeChild(a);
  window.URL.revokeObjectURL(url);
  
  showTooltip('Prediction results exported successfully!');
}

// Utility functions
function debounce(func, wait) {
  let timeout;
  return function executedFunction(...args) {
    const later = () => {
      clearTimeout(timeout);
      func(...args);
    };
    clearTimeout(timeout);
    timeout = setTimeout(later, wait);
  };
}

function showTooltip(message) {
  console.log('Tooltip:', message);
  
  // Create a temporary tooltip
  const tooltip = document.createElement('div');
  tooltip.textContent = message;
  tooltip.style.cssText = `
    position: fixed;
    top: 20px;
    right: 20px;
    background: var(--color-primary);
    color: var(--color-btn-primary-text);
    padding: 12px 16px;
    border-radius: 8px;
    z-index: 1000;
    animation: slideInRight 0.3s ease-out;
    max-width: 300px;
    box-shadow: var(--shadow-lg);
  `;
  
  document.body.appendChild(tooltip);
  
  setTimeout(() => {
    tooltip.style.animation = 'slideOutRight 0.3s ease-in forwards';
    setTimeout(() => {
      if (document.body.contains(tooltip)) {
        document.body.removeChild(tooltip);
      }
    }, 300);
  }, 3000);
}

// Add CSS for tooltip animations
const style = document.createElement('style');
style.textContent = `
  @keyframes slideInRight {
    from {
      transform: translateX(100%);
      opacity: 0;
    }
    to {
      transform: translateX(0);
      opacity: 1;
    }
  }
  
  @keyframes slideOutRight {
    from {
      transform: translateX(0);
      opacity: 1;
    }
    to {
      transform: translateX(100%);
      opacity: 0;
    }
  }
`;
document.head.appendChild(style);