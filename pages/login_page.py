
class LoginPage:
    def __init__(self, page_with_base_url):
        self.page = page_with_base_url
        self.username_input = "input[name='uid']"
        self.password_input = "input[name='password']"
        self.login_button = "input[name='btnLogin']"


    def login(self, username: str, password: str):
        self.page.fill(self.username_input, username)
        self.page.fill(self.password_input, password)
        self.page.click(self.login_button)
        self.page.wait_for_load_state("networkidle")

    def get_page_title(self):
        title=self.page.title()
        print("title-->",title)
        return title


