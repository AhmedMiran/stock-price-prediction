import pandas as pd

def adding_features(data):
    
    data.columns = [f"{col[0]}_{col[1]}" for col in data.columns]
    data['prev_close_AAPL']= data['Close_AAPL'].shift(1)
    data['MA5']= data['Close_AAPL'].rolling(5).mean()
    data=data.dropna()
    return data


def split_data(data):

    X = data.drop("Close_AAPL", axis=1)
    y=data["Close_AAPL"]

    split=int(len(X)*0.8)

    X_train=X.iloc[:split]
    X_test=X.iloc[split: ]

    y_train=y.iloc[:split]
    y_test=y.iloc[split:]

    return X_train,X_test,y_train,y_test
