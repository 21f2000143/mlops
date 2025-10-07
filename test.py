# Imports
import joblib
import pandas as pd


print("Inferencing on validation set 1")

# Load the model with joblib
saved_model = joblib.load('model.joblib')
print("✅ Model loaded successfully from GCS!")

val_ds = pd.read_csv('data/v1/data.csv')
X_val = val_ds[['sepal_length', 'sepal_width', 'petal_length', 'petal_width']]
y_val = val_ds['species']
predictions = saved_model.predict(X_val)
pred_df = pd.DataFrame({
    'actual': y_val,
    'predicted': predictions
})
pred_df.to_csv('inference_results.csv')

print("🎯 Inference complete and results saved to inference_results.csv")