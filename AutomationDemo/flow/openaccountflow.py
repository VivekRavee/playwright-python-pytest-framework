from business_logic.home import Home
from business_logic.login import Login
class OpenAccountFlow:
    def __init__(self,page):
        self.login = Login(page)
        self.home = Home(page)
    def execute(self,test_data):
        self.login.login(test_data["username"],test_data["password"])
        self.home.open_account(test_data["new account type"],test_data["from account number"])

