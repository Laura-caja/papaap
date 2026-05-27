from fastapi import FastAPI

app=  FastAPI()
@app.get("/")
def saludar():
    return "Hola API"

@app.get("/crear_agricultor")
def crear_agricultor():
    return "cambiar esto"