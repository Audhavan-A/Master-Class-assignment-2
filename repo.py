from User import User

class UserRepository:
    def __init__(self):
        self.Users = {}

    def create(self, User: User):
        self.Users[User.id] = User
        return User

    def get_by_id(self, id: int):
        return self.Users.get(id)

    def list_all(self):
        return list(self.Users.values())

    def update(self, User: User):
        if User.id in self.Users:
            self.Users[User.id] = User
            return True
        return False

    def delete(self, id: int):
        if id in self.Users:
            del self.Users[id]
            return True
        return False