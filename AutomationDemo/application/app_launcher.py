
class ApplicationLauncher:
    def __init__(self,page):
        self.page = page
    def launch_app(self,url):
        self.page.goto(url,wait_until="domcontentloaded")
        self.page.screenshot(path="LoginPage.png")