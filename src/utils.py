import matplotlib.pyplot as plt

plt.figure(figsize=(10,5))
plt.plot(y_test.values, label="Actual")
plt.plot(y_pred, label="Predicted")
plt.xlabel("Time (days)")
plt.ylabel("Stock Price (USD)")
plt.title("Actual vs Predicted Stock Prices")
plt.legend()
plt.show()s


#model check
from sklearn.metrics import mean_absolute_error, mean_squared_error
import numpy as np

baseline_preds = data["prev_close_AAPL"].iloc[len(y_train):]
baseline_mae = mean_absolute_error(y_test, baseline_preds)
baseline_rmse = np.sqrt(mean_squared_error(y_test, baseline_preds))

print("Baseline MAE:", baseline_mae)
print("Baseline RMSE:", baseline_rmse)