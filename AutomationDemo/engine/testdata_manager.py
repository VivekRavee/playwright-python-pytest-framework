from engine.excel_reader import ExcelReader

class TestDataManager:
    FLOW_DEPENDENCIES = {
        "login" : ["Login"],
        "openaccount" : ["Login","OpenAccount"]
    }
    def __init__(self,filepath):
        self.filepath = filepath
        self.data_cache = {}
    def load_sheet(self,sheet_name):
        if sheet_name not in self.data_cache:
            reader = ExcelReader(self.filepath,sheet_name)
            sheet_data = reader.read_test_cases()
            self.data_cache[sheet_name] = {
                row["tc_id"]:row
                for row in sheet_data
            }
        return self.data_cache[sheet_name]
    def get_test_data(self,test_data):
        testcase_id = test_data["tc_id"]
        flow_name = test_data["flow"].lower()
        
        required_sheets = self.FLOW_DEPENDENCIES.get(flow_name)
        if required_sheets is None:
            raise ValueError(f"Flow dependency not configured: {flow_name}")
        combined_data = {
            "testcase_id": testcase_id,
            "flow": flow_name,
            "url": test_data["url"]
        }

        for sheet_name in required_sheets:

            sheet_data = self.load_sheet(sheet_name)

            matching_data = sheet_data.get(testcase_id)

            if matching_data is None:
                raise ValueError(
                    f"Test case {testcase_id} not found "
                    f"in {sheet_name} sheet"
                )

            combined_data[sheet_name.lower()] = matching_data

        return combined_data
