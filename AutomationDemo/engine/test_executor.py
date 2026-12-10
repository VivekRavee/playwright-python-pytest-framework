from application.app_launcher import ApplicationLauncher

from flow.loginflow import LoginFlow
from flow.openaccountflow import OpenAccountFlow

class TestExecutor:
    def __init__(self,page):
        self.page = page
        self.launcher = ApplicationLauncher(page)
        self.flow_map = {
            "login": LoginFlow(page),
            "openaccount": OpenAccountFlow(page),
            #"transferfund": TransferFundFlow(page)
            }
    def execute(self,test_data):
        self.launcher.launch_app(test_data["url"])
        flow_name = test_data["flow"].lower()

        self.flow_map[flow_name].execute(test_data)
        #self.login.login(test_data["username"],test_data["password"])
        

