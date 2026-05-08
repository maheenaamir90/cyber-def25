import os
import pandas as pd
import joblib

# Load model
model = joblib.load("model.pkl")

input_path = "/input/logs"
output_path = "/output/alerts.csv"

results = []

for file in os.listdir(input_path):
    if file.endswith(".log"):
        file_path = os.path.join(input_path, file)

        with open(file_path, "r") as f:
            data = f.read()

        # Dummy prediction logic (replace with your model logic)
        prediction = model.predict([data])[0]

        results.append([file, prediction])

# Save results
df = pd.DataFrame(results, columns=["file", "prediction"])
df.to_csv(output_path, index=False)

print("Inference completed. Output saved to alerts.csv")
