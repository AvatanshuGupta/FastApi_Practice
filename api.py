from fastapi import FastAPI,HTTPException,Path,Query
import json

with open('data.json','rb') as file:
    data=json.load(file)

app=FastAPI()

@app.get('/')
def welcome():
    return "welcome"

@app.get('/view')
def view():
    return data

@app.get('/product_id/{id}')
def fetch_product_by_id(id : int=Path(...,description="unique product id")):
    for product in data:
        if product['id']==id:
            return product
    raise HTTPException(status_code=404,detail="id doesnt exist")

@app.get('/fetch_cat')
def fetch_cat(cat : str=Query(...,description="Fetch data by particular category")):
    valid_fields=['accessories','clothing','electronics']
    if cat not in valid_fields:
        raise HTTPException(status_code=422,detail=f"enter category from {valid_fields}")
    cat_data=[]
    for product in data:
        if product['category']==cat:
            cat_data.append(product)
    return cat_data