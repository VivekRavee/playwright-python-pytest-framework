from playwright.sync_api import expect

class Home:
    def __init__(self,page):
        self.page = page
    def open_account(self,account_type,existing_account):
        self.page.get_by_role("link", name="Open New Account").click()
        self.page.locator("#type").select_option(account_type)
        self.page.locator("#fromAccountId").select_option(str(existing_account))
        self.page.screenshot(path="Open new account details.png")
        self.page.get_by_role("button",name="Open New Account").click
        self.page.screenshot(path="Opened new account details.png")
