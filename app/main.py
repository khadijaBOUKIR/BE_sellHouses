from fastapi import FastAPI
import csv
app = FastAPI()

@app.get("/")
def root():
    return {"message": "Backend houses is running"}



@app.get("/listHouses")
def get_houses_from_csv():
    houses = []

    with open("house.csv", newline="", encoding="utf-8") as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            houses.append(row)

    return houses