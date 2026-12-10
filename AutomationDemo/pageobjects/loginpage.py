class LoginPage:
    def __init__(self,page):
        self.page = page
        self.Username = self.page.locator("[name='username']")
        self.Password = self.page.locator("[name='password']")
        self.LoginButton = self.page.get_by_role("button",name="Log In")
        self.AccountServicesHeader = self.page.get_by_role("heading", name="Account Services")

