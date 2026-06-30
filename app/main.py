from fastapi import FastAPI
import pickle


app = FastAPI()


model = pickle.load(
    open("model.pkl","rb")
)



@app.get("/")
def home():

    return {
        "status":"ML API running"
    }



@app.get("/predict/{words}")
def predict(words:int):


    result = model.predict(
        [[words]]
    )


    return {

        "word_count":words,
        "prediction":result[0]

    }