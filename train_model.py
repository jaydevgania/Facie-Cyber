import joblib
import pandas as pd
from sklearn.ensemble import IsolationForest
from sklearn.datasets import make_classification

# Generate synthetic anomaly detection dataset
X, _ = make_classification(n_samples=1000, n_features=6, n_informative=4, random_state=42)
df = pd.DataFrame(X, columns=["f1", "f2", "f3", "f4", "f5", "f6"])

# Train Isolation Forest model
model = IsolationForest(contamination=0.05, random_state=42)
model.fit(df)

# Save the model in blue_team folder
joblib.dump(model, "blue_team/model.pkl")
print("✅ Model trained and saved at: blue_team/model.pkl")
