# train_model.py
import pandas as pd
import numpy as np
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.ensemble import RandomForestRegressor
import joblib

data = pd.DataFrame(
    {
        "sqft": np.random.randint(500, 5000, 100),
        "bedrooms": np.random.randint(1, 6, 100),
        "location": np.random.choice(["Urban", "Suburban", "Rural"], 100),
        "price": np.random.randint(100000, 1000000, 100),
    }
)

numeric_features = ["sqft", "bedrooms"]
categorical_features = ["location"]

preprocessor = ColumnTransformer(
    transformers=[
        ("num", StandardScaler(), numeric_features),
        ("cat", OneHotEncoder(), categorical_features),
    ]
)

model = Pipeline(
    steps=[("preprocessor", preprocessor), ("regressor", RandomForestRegressor())]
)

X = data.drop("price", axis=1)
y = data["price"]
model.fit(X, y)

joblib.dump(model, "house_price_model.pkl")
print("Model pipeline saved!")
