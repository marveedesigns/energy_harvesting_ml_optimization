from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score
import joblib

def train_regression(df, model_path):
    X = df[['force_applied','material_thickness','frequency']]
    y = df['voltage_output']
    model = LinearRegression()
    model.fit(X, y)
    preds = model.predict(X)
    print('MSE:', mean_squared_error(y, preds))
    print('R2:', r2_score(y, preds))
    joblib.dump(model, model_path)
    return model
