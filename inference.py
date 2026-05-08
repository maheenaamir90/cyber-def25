import os
import pandas as pd
import joblib

# Load model
model = joblib.load("model.pkl")

input_path = "/input/logs"
output_path = "/output/alerts.csv"

results = []

for file in os.listdir(input_path):
    if file.endswith(".csv"):
        df = pd.read_csv(os.path.join(input_path, file))

        # Example prediction
        preds = model.predict(df)

        df["prediction"] = preds
        results.append(df)

if results:
    final_df = pd.concat(results)
    final_df.to_csv(output_path, index=False)

print("Inference completed. Results saved.")
