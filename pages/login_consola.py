class LoginPage:

    def __init__(self, page):
        self.page = page

    def go(self):
        self.page.goto("/login")

    def login(self, user, password):
        self.page.fill("#user", user)
        self.page.fill("#pass", password)
        self.page.click("button[type=submit]")