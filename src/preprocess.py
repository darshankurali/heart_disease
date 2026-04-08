import pandas as pd
from sklearn.preprocessing import StandardScaler
def load_data(path):
    df=pd.read_csv(path)
    return df
def preprocess(df):
    df=df.dropna()
    X = df.drop('target', axis=1)
    y = df['target']
    
    # Standardize the features
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)
    
    return X_scaled, y