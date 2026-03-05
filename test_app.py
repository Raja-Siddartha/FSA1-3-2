from app import predict

def test_prediction():
    result = predict(6)
    assert round(result) == 12

def test_prediction_small():
    result = predict(3)
    assert round(result) == 6
