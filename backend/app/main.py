from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from motor.motor_asyncio import AsyncIOMotorClient
from bson import ObjectId
import os


class Item(BaseModel):
    name: str


app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017/mydb")
client = AsyncIOMotorClient(MONGO_URI)
db = client.get_default_database()


def _oid_to_str(doc):
    if not doc:
        return doc
    doc["id"] = str(doc.pop("_id"))
    return doc


@app.get("/items")
async def list_items():
    cursor = db.items.find()
    items = []
    async for doc in cursor:
        items.append(_oid_to_str(doc))
    return items


@app.post("/items")
async def create_item(item: Item):
    try:
        doc = item.dict()
        result = await db.items.insert_one(doc)
        inserted = await db.items.find_one({"_id": result.inserted_id})
        return _oid_to_str(inserted)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.delete("/items/{item_id}")
async def delete_item(item_id: str):
    from bson import ObjectId

    result = await db.items.delete_one({"_id": ObjectId(item_id)})
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Not found")
    return {"deleted": item_id}
