import pandas as pd
import joblib

# Load saved files
model = joblib.load("model/house_price_model.pkl")
scaler = joblib.load("model/scaler.pkl")
feature_columns = joblib.load("model/feature_columns.pkl")

print("====== House Price Prediction ======")

# --------------------------
# User Input
# --------------------------

area = float(input("Area (sq ft): "))
bedrooms = int(input("Bedrooms: "))
bathrooms = int(input("Bathrooms: "))
stories = int(input("Stories: "))
parking = int(input("Parking Spaces: "))

mainroad = input("Main Road (yes/no): ").lower()
guestroom = input("Guest Room (yes/no): ").lower()
basement = input("Basement (yes/no): ").lower()
hotwater = input("Hot Water Heating (yes/no): ").lower()
airconditioning = input("Air Conditioning (yes/no): ").lower()
prefarea = input("Preferred Area (yes/no): ").lower()

print("\nFurnishing Status")
print("1. furnished")
print("2. semi-furnished")
print("3. unfurnished")

choice = input("Choose (1/2/3): ")

if choice == "1":
    furnishing = "furnished"
elif choice == "2":
    furnishing = "semi-furnished"
else:
    furnishing = "unfurnished"

# --------------------------
# Create Feature Dictionary
# --------------------------

input_data = {col: 0 for col in feature_columns}

input_data["area"] = area
input_data["bedrooms"] = bedrooms
input_data["bathrooms"] = bathrooms
input_data["stories"] = stories
input_data["parking"] = parking

input_data["total_rooms"] = bedrooms + bathrooms

# Binary Features
input_data[f"mainroad_{mainroad}"] = 1
input_data[f"guestroom_{guestroom}"] = 1
input_data[f"basement_{basement}"] = 1
input_data[f"hotwaterheating_{hotwater}"] = 1
input_data[f"airconditioning_{airconditioning}"] = 1
input_data[f"prefarea_{prefarea}"] = 1

# Furnishing
input_data[f"furnishingstatus_{furnishing}"] = 1

# --------------------------
# Convert to DataFrame
# --------------------------

input_df = pd.DataFrame([input_data])

# Keep same column order
input_df = input_df[feature_columns]

# Scale
input_scaled = scaler.transform(input_df)

# Predict
prediction = model.predict(input_scaled)

print("\n==============================")
print(f"Predicted House Price : ₹{prediction[0]:,.2f}")
print("==============================")