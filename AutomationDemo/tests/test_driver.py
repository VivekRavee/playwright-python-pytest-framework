from engine.test_executor import TestExecutor
from engine.excel_reader import ExcelReader
import pytest

class TestDriver:
    reader = ExcelReader("testdata/TestCases.xlsx")

    data = reader.read_test_cases()

    @pytest.mark.parametrize("test_data", data)
    def test_driver(self,page,test_data):
        executor = TestExecutor(page)
        executor.execute(test_data)
        
