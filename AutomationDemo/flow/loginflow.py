from business_logic.login import Login

class LoginFlow:
    def __init__(self,page):
        self.login = Login(page)
    def execute(self, test_data):
        self.login.login(test_data["username"],test_data["password"])
