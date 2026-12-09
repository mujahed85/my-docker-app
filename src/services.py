def create_prediction(value: float) -> dict:
    """Return a simple demonstration result.

    Replace this function with your trained ML model's prediction logic.
    """
    return {
        "input": value,
        "prediction": value * 2,
        "note": "Demo prediction: input multiplied by 2.",
    }
