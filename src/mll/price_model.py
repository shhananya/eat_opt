from sklearn.linear_model import LinearRegression
import numpy as np

# Training data: [average_competitor_price, category_encoded]
X = np.array([
    [30, 0],   # Skincare
    [50, 1],   # Electronics
    [40, 0],   # Skincare
    [70, 2],   # Eco Products
    [60, 2],   # Eco Products
    [45, 1],   # Electronics
])

# Target: suggested selling price
y = np.array([29, 52, 39, 72, 68, 47])

# Train the model
model = LinearRegression()
model.fit(X, y)

# Mapping for categories
category_map = {
    "skincare": 0,
    "electronics": 1,
    "eco products": 2
}

# Predictor function
def predict_price(avg_competitor_price: float, category: str) -> float:
    category = category.lower().strip()
    category_encoded = category_map.get(category, 0)  # Default to skincare if unknown
    input_data = np.array([[avg_competitor_price, category_encoded]])
    predicted_price = model.predict(input_data)[0]
    return round(predicted_price, 2)

if __name__ == "__main__":
    result = predict_price(55, "Eco Products")
    print(f"Predicted price: ${result}")
