
# HERE, WE BUILD AN API FOR THE MODEL USING THE `POST` METHOD

from fastapi import FastAPI
from fastapi.responses import JSONResponse
from schema.user_input import UserInput
from model.predict import predict_output, model, MODEL_VERSION
from schema.prediction_response import PredictionResponse


app = FastAPI()


# The first home endpoint we created here is human readable
@app.get("/")
def home():
    return {"message": "Insurance Premium Prediction API"}


# This one is machine readable. It is for machines during deployment on cloud services.
@app.get("/health")
def health_check():
    return{
        "status": "OK",
        "version": "MODEL_VERSION",
        "model_loaded": model is True
        # model is defined above, remember?
    }


@app.post("/predict", response_model=PredictionResponse)
def predict_premium(data: UserInput):
    # we will here get data from the request body that will go directly to the pydantic model which will work on it, validate it, and extract the computed fields, then it will be returned in the form of the `data` as specified.
    user_input = {
        "bmi": data.bmi,
        "age_group": data.age_group,
        "lifestyle_risk": data.lifestyle_risk,
        "city_tier": data.city_tier,
        "income_lpa": data.income_lpa,
        "occupation": data.occupation
    }   #This is the input we will pass to the ml model

    try:
        
        prediction = predict_output([user_input])
        # This will give the output in a list and we will need the 0th item of that list. 

        return JSONResponse(status_code=200, content={"response": prediction})

    except Exception as e:

        return JSONResponse(status_code=500, content=str(e))
