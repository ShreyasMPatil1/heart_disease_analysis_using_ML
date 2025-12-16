import os
import pandas as pd

USERS_PATH = os.path.join(os.path.dirname(__file__), '../data/users.csv')

class UserAuth:
    def __init__(self):
        self.users = self.load_users()

    def load_users(self):
        if os.path.exists(USERS_PATH):
            return pd.read_csv(USERS_PATH)
        else:
            return pd.DataFrame(columns=['username', 'password'])

    def save_users(self):
        self.users.to_csv(USERS_PATH, index=False)

    def user_exists(self, username):
        return username in self.users['username'].values

    def register(self, username, password):
        if self.user_exists(username):
            return False
        new_row = pd.DataFrame([{'username': username, 'password': password}])
        self.users = pd.concat([self.users, new_row], ignore_index=True)
        self.save_users()
        return True

    def login(self, username, password):
        user = self.users[(self.users['username'] == username) & (self.users['password'] == password)]
        return not user.empty

user_auth = UserAuth()


