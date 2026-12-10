from playwright.sync_api import expect
from pageobjects.homepage import HomePage
class Home:
    def __init__(self,page):
        self.page = page
        self.homepage = HomePage(page)
    def open_account(self,account_type,existing_account):
        self.homepage.OpenNewAccountLink.click()
        self.homepage.AccountTypeDropdown.select_option(account_type)
        self.homepage.FromAccountID.select_option(str(existing_account))
        self.page.screenshot(path="Open new account details.png")
        self.homepage.OpenNewAccountButton.click
        self.page.screenshot(path="Opened new account details.png")
