from fastapi import FastAPI, Request, Response, status, HTTPException

app = FastAPI()

users = [{
    "id": 1,
    "name": "Vivek",
    "age" : 20,
    "city" : "Karnal",
    "password" : "hello@12345"
}]

@app.get("/users")
def get_users():
    return users

@app.post("/user")
async def create_user(request : Request, response : Response):
    user = await request.json()
    users.append(user)
    return {
        "data_recieved" : users
    }

@app.get("/user/{user_id}")
async def get_user(user_id : int, response : Response):
    for index, user in enumerate(users):
        if user["id"] == user_id:
            response.status_code = status.HTTP_200_OK
            return users[index]

@app.put("/user/{user_id}")
async def update_user(user_id : int, request : Request, response: Response):
    update_user = await request.json()
    for index , user in enumerate(users):
        if user["id"] == user_id:
            user[index].update(update_user)
            response.status_code = status.HTTP_200_OK
        return {
            "data_recieved" : users[index]
        }

@app.delete("/user/{user_id}")
async def delete_user(user_id: int, request : Request, response: Response):
    for index, user in enumerate(users):
        if user["id"] == user_id:
            del users[index]
            response.status_code = status.HTTP_204_NO_CONTENT
            return
    raise HTTPException(status_code=404, detail="user not found")