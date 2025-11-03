from playwright.sync_api import Page
import random
import string
from helper.RandomDataGeneration import generate_full_name, random_90_dob, random_area, random_city, random_state, \
    random_mobile_number, generate_random_email, random_password


class AddCustomerPage:
    def __init__(self, page_with_base_url):
        self.page = page_with_base_url
        self.click_new_customer="//a[text()='New Customer']"
        self.customer_name_input = "input[name='name']"
        self.gender_male_radio = "input[value='m']"
        self.gender_female_radio = "input[value='f']"
        self.dob_input = "input[name='dob']"
        self.address_textarea = "textarea[name='addr']"
        self.city_input = "input[name='city']"
        self.state_input = "input[name='state']"
        self.pin_input = "input[name='pinno']"
        self.telephone_input = "input[name='telephoneno']"
        self.email_input = "input[name='emailid']"
        self.password_input = "input[name='password']"
        self.submit_button = "input[name='sub']"
        self.reset_button = "input[name='res']"

    def click_new_customer(self, ):
        self.page.click(self.customer_name_input)

    def fill_customer_form(self,name,gender,dob,address,city,state,pin,telephone,email,password):
        name=generate_full_name()
        self.page.fill(self.customer_name_input, name)
        gender = random.choice(["male", "female"]).lower()
        if gender.lower() == 'male':
            self.page.check(self.gender_male_radio)
        else:
            self.page.check(self.gender_female_radio)
        dob=random_90_dob()
        self.page.fill(self.dob_input, dob)
        address=random_area()
        self.page.fill(self.address_textarea, address)
        city=random_city()
        self.page.fill(self.city_input, city)
        state=random_state()
        self.page.fill(self.state_input, state)
        pin= str(random.randint(300001, 344999))
        self.page.fill(self.pin_input, pin)
        telephone=random_mobile_number()
        self.page.fill(self.telephone_input, telephone)
        email=generate_random_email()
        self.page.fill(self.email_input, email)
        password=random_password()
        self.page.fill(self.password_input, password)

    def submit(self):
        self.page.click(self.submit_button)
        self.page.wait_for_load_state("networkidle")

    def get_success_message(self):
        return self.page.inner_text("body")
