from application.app_launcher import ApplicationLauncher

from flow.loginflow import LoginFlow
from flow.openaccountflow import OpenAccountFlow
from engine.testdata_manager import TestDataManager


class TestExecutor:
    data_manager = TestDataManager(
        "testdata/TestCases.xlsx"
    )
    def __init__(self,page):
        self.page = page
        self.launcher = ApplicationLauncher(page)
        self.flow_map = {
            "login": LoginFlow(page),
            "openaccount": OpenAccountFlow(page),
            #"transferfund": TransferFundFlow(page)
            }
    def execute(self,test_data):
        flow_name = test_data["flow"].lower()
        combined_data = self.data_manager.get_test_data(test_data)
        self.launcher.launch_app(test_data["url"])
        flow = self.flow_map.get(flow_name)
        if flow is None:
            raise ValueError(
                f"Unsupported flow: {flow_name}"
            )
        flow.execute(combined_data)
        #self.flow_map[flow_name].execute(test_data)
        #self.login.login(test_data["username"],test_data["password"])
        

