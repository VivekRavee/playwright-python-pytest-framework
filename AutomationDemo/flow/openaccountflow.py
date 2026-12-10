from business_logic.home import Home
from business_logic.login import Login
class OpenAccountFlow:
    def __init__(self,page):
        self.login = Login(page)
        self.home = Home(page)
    def execute(self,test_data):
        login_data = test_data["login"]
        self.login.login(login_data["username"],login_data["password"])
        
        account_data = test_data["openaccount"]
        self.home.open_account(account_data["new account type"],account_data["from account number"])


