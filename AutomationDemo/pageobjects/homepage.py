class HomePage:
    def __init__(self, page):
        self.page = page
        self.OpenNewAccountLink= self.page.get_by_role("link", name="Open New Account")
        self.AccountTypeDropdown =self.page.locator("#type")
        self.FromAccountID= self.page.locator("#fromAccountId")
        self.OpenNewAccountButton = self.page.get_by_role("button",name="Open New Account")