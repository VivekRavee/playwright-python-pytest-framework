from openpyxl import load_workbook

class ExcelReader:
    def __init__(self,filepath,sheet_name="TestCases"):
        self.file_path= filepath
        self.sheet_name= sheet_name
    def read_test_cases(self):
        workbook = load_workbook(self.file_path,data_only=True)
        try:
            sheet = workbook[self.sheet_name]
            headers = [cell.value for cell in sheet[1]]
            test_cases = []
            for row in sheet.iter_rows(min_row=2,values_only=True):
                row_data = dict(zip(headers, row))
                if self.sheet_name.lower() == "testcases":
                    run_status = row_data.get("Run_Status")
                    if str(run_status).strip().lower() not in ("true","yes","1"):
                        continue
                test_case = {
                    key.strip().lower(): value
                    for key, value in row_data.items()
                    if isinstance(key, str)
                }
                test_cases.append(test_case)
            return test_cases
        finally:
            workbook.close()
