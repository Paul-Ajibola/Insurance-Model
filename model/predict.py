import pickle
import pandas as pd


# Import the ml model
with open("model/modelnew.pkl", "rb") as f:
    model = pickle.load(f)

# MLFlow: In an ideal situation, we are supposed to extract this from MLFlow.
MODEL_VERSION = "1.0.0"

# Extract the name of class labels from model (for probabilities)
class_labels = model.classes_.tolist()


def predict_output(user_input: dict):
    # function receives a dataframe

    # convert dict into a dataframe
    df = pd.DataFrame(user_input)

    # put it inside the model
    predicted_class = model.predict(df)[0]

    # get probabilities for all classes
    probabilities = model.predict_proba(df)[0]   #since we have three classes [low, medium and high]
    confidence = max(probabilities)

    # create mapping: {class_name: probability}
    class_probs = dict(zip(class_labels, map(lambda p: round(p, 4), probabilities)))

    return {
        "predicted_category": predicted_class,
        "confidence": round(confidence, 4),
        "class_probabilities": class_probs
    }


