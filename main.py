from fastapi import FastAPI, HTTPException
from User import User
from service import UserService
app = FastAPI()

User_service = UserService()

@app.post("/User/", status_code=201)
def create_User(User: User):
    return User_service.add_User(User)

@app.get("/User/",)
def read_Users():
    return User_service.get_all_Users()

@app.get("/User/{User_id}")
def read_User(User_id: int):
    User = User_service.get_User(User_id)
    if not User:
        raise HTTPException(status_code=404, detail="User not found")
    return User

@app.put("/User/{User_id}")
def update_User(User_id: int, User: User):
    if User_id != User.id:
        raise HTTPException(status_code=400, detail="ID mismatch")
    
    success = User_service.update_User(User)
    if not success:
        raise HTTPException(status_code=404, detail="User not found")
    return {"message": "Updated successfully"}

@app.delete("/User/{User_id}")
def delete_User(User_id: int):
    success = User_service.remove_User(User_id)
    if not success:
        raise HTTPException(status_code=404, detail="User not found")
    return {"message": "Deleted successfully"}