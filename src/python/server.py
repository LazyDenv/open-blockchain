#Copyright (C) 2026  LazyDenv

#This program is free software: you can redistribute it and/or modify
#it under the terms of the GNU Affero General Public License as published by
#the Free Software Foundation, either version 3 of the License, or
#(at your option) any later version.


import sys, os, fastapi, hashlib, uvicorn, time
from fastapi import FastAPI, Body

sys.path.append(os.path.dirname(os.path.abspath(__file__))) #что-бы точно библиотеки из src/python/libs/*.py импортировались

blockchain_server = FastAPI() #создаём fastapi 
blockchain_data = [] #здесь ханим данные блокчейна и да мы их не записываем в файл 
difficulty = 2 #стандартная сложность защиты блокчейна 

def calculate_hash(index, prev_hash, timestamp, data, nonce):
    value = f"{index}{prev_hash}{timestamp}{data}{nonce}".encode()
    return hashlib.sha256(value).hexdigest()

@blockchain_server.get("/status")
def get_status():
    return {"status:" "running", "blocks_count": len(blockchain_data), "difficulty": difficulty}

@blockchain_server.get("/blocks")
def get_blocks():
    return blockchain_data

@blockchain_server.post("/set_difficulty")
def set_difficulty(payload: dict = Body(...)):
    global difficulty
    difficulty = payload.get("difficulty", 2)
    return  {"status": "sucsess", "difficulty": difficulty}

@blockchain_server.post("/mine_block")
def mine_block(payload: dict = Body(...)):
    global blockchain_data
    data = payload.get("data", "")
    prev_hash = "0"*64 if not blockchain_data else blockchain_data[-1]["hash"]
    index = len(blockchain_data)
    timestamp = time.time()
    nonce = 0
    target = "0" * difficulty

    while True:
        current_hash = calculate_hash(index, prev_hash, timestamp, data, nonce)
        if current_hash.startswith(target):
            new_block = {"index": index, "prev_hash": prev_hash, "timestamp": timestamp, "data": data, "nonce": nonce}
            blockchain_data.append(new_block)
            return {"status": "mined", "block": new_block}
        nonce += 1

def run_blockchain_server():
    if not blockchain_data:
        t = time.time()
        blockchain_data.append({"index": 0, "previous_hash": "0"*64, "timestamp": t, "data": "Genesis Block", "nonce": 0, "hash": "0000"})
    uvicorn.run(blockchain_server, host="127.0.0.1", port=8000, log_level="warning")


if __name__ == "__main__"
    run_blockchain_server()

