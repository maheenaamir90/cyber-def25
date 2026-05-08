# Import libraries
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
import pickle

# 🔷 Step 1: Load Dataset
# Make sure your CSV file is in the same folder
df = pd.read_csv("data.csv")

# 🔷 Step 2: Separate Features & Target
# Change 'label' to your actual target column name
X = df.drop("label", axis=1)
y = df["label"]

# 🔷 Step 3: Split Data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# 🔷 Step 4: Train Model
model = RandomForestClassifier()
model.fit(X_train, y_train)

# 🔷 Step 5: Save Model
with open("model.pkl", "wb") as f:
    pickle.dump(model, f)

print("✅ Model trained and saved as model.pkl")
