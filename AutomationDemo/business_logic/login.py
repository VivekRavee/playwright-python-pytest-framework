class Login:
    def __init__(self,page):
        self.page = page
    def login(self,username,password):
        #keeping the locators and data here for now, later moved to page objects separately
        self.page.get_by_placeholder("Email").fill(username)
        self.page.get_by_placeholder("Password").fill(password)
        self.page.get_by_role("button",name="Login").click()
        assert self.page.get_by_test_id("header-logo").get_attribute("alt") == "QA Automation Labs"