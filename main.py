import os
from src.data_simulation import load_data
from src.regression_model import train_regression
from src.visualization import plot_force_vs_voltage

base = os.path.dirname(__file__)
data_path = os.path.join(base, 'data', 'piezoelectric_data.csv')
results_path = os.path.join(base, 'results')
os.makedirs(results_path, exist_ok=True)
model_path = os.path.join(results_path, 'piezo_regression_model.joblib')
plot_path = os.path.join(results_path, 'force_vs_voltage.png')

df = load_data(data_path)
model = train_regression(df, model_path)
plot_force_vs_voltage(df, plot_path)
print('Energy harvesting project complete. Results in', results_path)
