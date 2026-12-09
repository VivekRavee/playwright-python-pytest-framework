from application.app_launcher import ApplicationLauncher
from business_logic.login import Login

class TestExecutor:
    def __init__(self,page):
        self.page = page
        self.launcher = ApplicationLauncher(page)
        self.login = Login(page)
    def execute(self,test_data):
        self.launcher.launch_app(test_data["url"])
        self.login.login(test_data["username"],test_data["password"])
        self.page.screenshot(path="Afterlogin.png")

