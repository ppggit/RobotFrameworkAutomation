import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from robot.api.deco import keyword
from apis.user_api import UserAPI

class APILib:
    def __init__(self):
        self.user_api = UserAPI()

    @keyword
    def create_user(self, name, job):
        response = self.user_api.create_user(name, job)
        return response.json()

    @keyword
    def get_user(self, user_id):
        response = self.user_api.get_user(user_id)
        return response.json()

    @keyword
    def update_user(self, user_id, name, job):
        response = self.user_api.update_user(user_id, name, job)
        return response.json()

    @keyword
    def delete_user(self, user_id):
        response = self.user_api.delete_user(user_id)
        return response.status_code