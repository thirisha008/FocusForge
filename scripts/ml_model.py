import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report

data_file = "../data/processed/merged_dataset.csv"

df = pd.read_csv(data_file)

# Target column (you must create this manually)
target = 'Productivity'

# Features
X = df.drop(columns=[target, 'date'])
y = df[target]

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Model
model = RandomForestClassifier()
model.fit(X_train, y_train)

# Predictions
y_pred = model.predict(X_test)

print("📊 Model Performance:\n")
print(classification_report(y_test, y_pred))

# Save predictions
df['Predicted'] = model.predict(X)
df.to_csv("../outputs/predictions.csv", index=False)

print("✅ Predictions saved!")

# Feature importance
importances = model.feature_importances_
features = X.columns

importance_df = pd.DataFrame({
    'Feature': features,
    'Importance': importances
}).sort_values(by='Importance', ascending=False)

print("\n🔍 Top Factors Affecting Productivity:\n")
print(importance_df.head(10))