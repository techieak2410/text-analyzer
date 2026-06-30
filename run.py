from fastapi import FastAPI
app=FastAPI()
@app.get("/")
def home():
	return {
		"message":"Text Analyser Running"
	}
@app.get("/analyze/{text}")
def analyze(text:str):
	return {
		"text":text,
		"words":len(text.split()),
		"characters":len(text)	
	}
