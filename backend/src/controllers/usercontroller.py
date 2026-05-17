from src.controllers.controller import Controller
from src.util.dao import DAO

import re
emailValidator = re.compile(r'[^@]+@[^@]+\.[^@]+')

class UserController(Controller):
    def __init__(self, dao: DAO):
        super().__init__(dao=dao)

    def get_user_by_email(self, email: str):
        
        users = self.dao.find({'email': email})

    if len(users) == 0:
        return None

    return users[0]

    def update(self, id, data):
        try:
            update_result = super().update(id=id, data={'$set': data})
            return update_result
        except Exception as e:
            raise
