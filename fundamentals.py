from fastapi import FastAPI

app = FastAPI() # initilisation of fastapi

items = [
    {"id":1,"name":"Item one"},
    {"id":2,"name":"Item two"},
    {"id":3,"name":"Item three"} 
]

# after initilisation we can create routes
@app.get("/health") # the decorator
def health_check():
    return {"status":"ok"} # return dictionary  which is later serialised to json

@app.get("/items")
def get_items():
    return items

@app.get("/items/{item_id}")
def get_item(item_id: int): # initly got 500 response because i missed the function arguments, 
    for item in items:
        if item["id"] == item_id:
            return item
    return {"error":"Item not found"}

@app.post("/items")
def create_item(item: dict):
    items.append(item) # appends the item to the items list of dic.
    return items