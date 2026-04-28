# code here
# code fastapi 
from fastapi import FastAPI
import pandas as pd
#cara check api/docs contoh dsini http://127.0.0.1:8000/docs

# Create object
app = FastAPI()

# Create endpoint
@app.get("/")
def handleGetAll():
    return {
        "Message": "Hello Human"
    }

@app.get("/data")
def handleGetData():
    # Baca Data dari csv, mengkonvert data menjadi JSON{} dan memberikan respon
    df = pd.read_csv("bikeshare_trips.csv")
    df = df.dropna()
    result = df.to_dict(orient="records") #mengkonvert JSON{}
    return {
        "data" : result
    }

@app.get("/data/{trip_id}")
def handleGetDataFilter(trip_id:str):
    df = pd.read_csv("bikeshare_trips.csv")
    df = df.dropna()
    df.query(f"trip_id=={trip_id}")
    # print(df."trip-id")
    result = df.to_dict(orient="records") #mengkonvert JSON{}
    return {
        "data" : result
    }

# # Latihan delete endpoint 
# @app.delete("/data/{trip_id}")
# def handleDeleteDataFilter(trip_id:int):
#     df = pd.read_csv("bikeshare_trips.csv")
#     df = df.dropna()
#     # df= df.drop(trip-id=[trip_id]) #Menghapus data
#     # print(df."trip-id")
#     result = df.to_dict(orient="records") #mengkonvert JSON{}
#     #Melakukan filter ulang
#     return {
#         "data" : result
#     }

