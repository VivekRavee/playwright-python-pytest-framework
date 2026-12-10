class LoginPage:
    def __init__(self,page):
        self.page = page
        self.Username = self.page.locator("[name='username']")
        self.Password = self.page.locator("[name='password']")

