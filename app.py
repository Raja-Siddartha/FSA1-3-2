import numpy as np
from sklearn.linear_model import LinearRegression

# Training data
X = np.array([[1], [2], [3], [4], [5]])
y = np.array([2, 4, 6, 8, 10])

# Train model
model = LinearRegression()
model.fit(X, y)

def predict(value):
    value = np.array([[value]])
    prediction = model.predict(value)
    return prediction[0]

if __name__ == "__main__":
    result = predict(6)
    print("Prediction:", result)
