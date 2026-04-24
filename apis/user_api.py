from apis.base_api import BaseAPI

class UserAPI(BaseAPI):
    def __init__(self):
        super().__init__("https://reqres.in/api")

    def create_user(self, name, job):
        data = {"name": name, "job": job}
        return self.post("/users", json=data)

    def get_user(self, user_id):
        return self.get(f"/users/{user_id}")

    def update_user(self, user_id, name, job):
        data = {"name": name, "job": job}
        return self.put(f"/users/{user_id}", json=data)

    def delete_user(self, user_id):
        return self.delete(f"/users/{user_id}")