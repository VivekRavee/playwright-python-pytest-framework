from playwright.sync_api import expect
from pageobjects.loginpage import LoginPage
class Login:
    def __init__(self,page):
        self.page = page
        self.loginpage = LoginPage(page)
    def login(self,username,password):
        #keeping the locators and data here for now, later moved to page objects separately
        self.loginpage.Username.fill(username)
        self.loginpage.Password.fill(password)
        self.page.get_by_role("button",name="Log In").click()
        expect (self.page.get_by_role("heading", name="Account Services")).to_be_visible()
        print("Logged in Succesfully")
        self.page.screenshot(path="Afterlogin.png")
