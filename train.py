import os
import joblib
from sklearn.datasets import fetch_california_housing
from sklearn.ensemble import GradientBoostingRegressor
from sklearn.metrics import r2_score
from sklearn.model_selection import train_test_split

X, y = fetch_california_housing(return_X_y=True)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model = GradientBoostingRegressor(
    n_estimators=200, max_depth=5, learning_rate=0.1, random_state=42
)
model.fit(X_train, y_train)

print(f"Test R2: {r2_score(y_test, model.predict(X_test)):.3f}")

os.makedirs("model", exist_ok=True)
joblib.dump(model, "model/model.joblib")
print("Saved model/model.joblib")
