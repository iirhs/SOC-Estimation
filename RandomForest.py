#To read the excel
import pandas as pd
df = pd.read_excel('path_to_your_excel_file.xlsx')
nominal_capacity = 30
df['SOC(%)'] = df['Remaining Capacity (Ah)'] / nominal_capacity*100
x = df[['Voltage (V)','Current (A)','Time (Sec)', 'Energy (Wh)','Remaining Capacity (Ah)']]
y = df['SOC(%)']

#To split the data into training and testing data sets
from sklearn.model_selection import train_test_split
x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.2, random_state=42)

#To train the data set
from sklearn.ensemble import RandomForestRegressor
model = RandomForestRegressor(n_estimators=100, random_state=42)
model.fit(x_train, y_train)

#To test the data set
from sklearn.metrics import mean_squared_error, r2_score
y_pred = model.predict(x_test)
import numpy as np
rmse = np.sqrt(mean_squared_error(y_test, y_pred))
r2 = r2_score(y_test, y_pred)
print(f"RMSE: {rmse:.2f}")
print(f"R2: {r2:.2f}")

#To print the results in excel
results = x_test.copy()
results['Actual SOC'] = y_test.values
results['Predicted SOC'] = y_pred
results_sorted = results.sort_values(by='Time (Sec)')
results_sorted.to_excel('SOC_predictions_sorted.xlsx', index=False)
results_sorted.reset_index(drop=True, inplace=True)

#To plot the results
import matplotlib.pyplot as plt
plt.figure(figsize=(8,5))
plt.plot(results_sorted['Actual SOC'],label='Actual SOC', marker='o')
plt.plot(results_sorted['Predicted SOC'], label='Predicted SOC', linestyle='--', marker='x')
plt.xlabel("Sample Index (Sorted by time)")
plt.ylabel("SOC (%)")
plt.title("Actual vs Predicted SOC")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()

#To save the model
# from joblib import dump, load
# dump(model, 'SOC_predictor.joblib')