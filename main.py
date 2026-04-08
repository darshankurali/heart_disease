from src.preprocess import load_data, preprocess
from src.train import train_model
from src.evaluate import evaluate_model
from src.predict import predict
def main():
    # Load and preprocess data
    df = load_data('data/heart.csv')
    X, y = preprocess(df)
    
    # Train the model
    model, X_test, y_test = train_model(X, y)
    
    # Evaluate the model
    evaluate_model(model, X_test, y_test)
    
    # Example prediction
    sample = X_test[0]
    print("Prediction:", predict(sample))
if __name__ == "__main__":
    main()