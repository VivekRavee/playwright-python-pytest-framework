from business_logic.login import Login

class LoginFlow:
    def __init__(self,page):
        self.login = Login(page)
    def execute(self, test_data):
        login_data = test_data["login"]
        self.login.login(login_data["username"],login_data["password"])
