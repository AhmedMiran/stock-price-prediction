from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

def train_model(X_train,X_test,y_train,y_test):

    model=LinearRegression()
    model.fit(X_train,y_train)

    y_pred = model.predict(X_test)

    print("MAE:", mean_absolute_error(y_test, y_pred))
    print("RMSE:", mean_squared_error(y_test, y_pred, squared=False))
    print("R²:", r2_score(y_test, y_pred))

    return y_test, y_pred
    
def predict_stock():
    # User input
    high_price = float(input("Enter today's highest price: "))
    low_price = float(input("Enter today's lowest price: "))
    open_price = float(input("Enter today's opening price: "))
    volume = float(input("Enter today's volume: "))
    prev_close = float(input("Enter yesterday's closing price: "))
    ma5 = float(input("Enter 5-day moving average: "))

    # Combine into correct shape
    user_features = np.array([[high_price, low_price, open_price, volume, prev_close, ma5]])

    # Predict
    predicted_close = model.predict(user_features)
    print(f"📈 Predicted Close Price: {predicted_close[0]:.2f}")


