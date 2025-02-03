from typing import Union
from fastapi import FastAPI
from pydantic import BaseModel
from mem0 import AsyncMemoryClient
import os
from dotenv import load_dotenv
from letta_client import AsyncLetta

import utils.transport
import utils.session
# Load environment variables first
load_dotenv()

# Then create the client
client = AsyncMemoryClient(api_key=os.getenv("MEM0AI_API_KEY"))
letta_client = AsyncLetta(base_url="http://localhost:8283")
app = FastAPI()

letta_client.create_user(user_id="alex")
letta_client.add_message(user_id="alex", message="Hi, I'm Alex. I'm a vegetarian and I'm allergic to nuts.")
letta_client.agents.create(name="alex", user_id="alex")

messages = [
    {"role": "user", "content": "Hi, I'm Alex. I'm a vegetarian and I'm allergic to nuts."},
    {"role": "assistant", "content": "Hello Alex! I've noted that you're a vegetarian and have a nut allergy. I'll keep this in mind for any food-related recommendations or discussions."}
]
client.add(messages, user_id="alex")



class Item(BaseModel):
    name: str
    price: float
    is_offer: Union[bool, None] = None


@app.get("/")
def read_root():
    return {"Hello": "World"}


@app.get("/items/{item_id}")
def read_item(item_id: str, q: Union[str, None] = None):
    # query = "What can I cook for dinner tonight?"
    response = client.search(q, user_id=item_id)
    return {"item_id": item_id, "q": q, "response": response}


@app.put("/items/{item_id}")
def update_item(item_id: str, item: Item):
    return {"item_name": item.name, "item_id": item_id}