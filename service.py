from msa2.User import User
from repo import UserRepository


class UserService:
    def __init__(self):
        self.repository = UserRepository()

    def add_User(self, User: User):
        return self.repository.create(User)

    def get_User(self, User_id: int):
        return self.repository.get_by_id(User_id)

    def get_all_Users(self):
        return self.repository.list_all()

    def update_User(self, User: User):
        return self.repository.update(User)

    def remove_User(self, User_id: int):
        return self.repository.delete(User_id)