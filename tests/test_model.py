from model import baseline_model, improved_model

def test_baseline_model():
    assert baseline_model(5) == 5

def test_improved_model():
    assert improved_model(5) == 10
