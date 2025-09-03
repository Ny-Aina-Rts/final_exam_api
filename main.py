from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List

from starlette.responses import JSONResponse

app = FastAPI()


class Characteristic(BaseModel):
    max_speed: int
    max_fuel_capacity: int

class Car(BaseModel):
    identifier: str
    brand: str
    model: str
    characteristics: Characteristic

cars: List[Car] = []

@app.get("/ping")
def ping():
    return "pong"

@app.post("/cars", status_code=201)
def create_car(vaika: Car):
    cars.append(vaika)
    return vaika

@app.get("/cars", response_model=List[Car])
def get_cars():
    return cars

@app.get("/cars/{id}")
def get_car(id: str):
    for car in cars:
        if car.identifier == id:
            return car
    else:
        JSONResponse(status_code=404, content=f"Car with id {id} not found")
        return None

