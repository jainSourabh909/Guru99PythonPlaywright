import random
import string

def generate_random_email():
    random_username = "Sourabh" + str(random.randint(111,999))
    domains = ['gmail.com', 'yahoo.com', 'outlook.com', 'hotmail.com', 'mail.com', 'proton.me']
    random_domain = random.choice(domains)
    random_email = f"{random_username}@{random_domain}"
    print("random_email-->",random_email)
    return random_email

def generate_full_name():
    first_names = ["Alice", "Bob", "Charlie", "Diana", "Eve", "Frank", "Grace", "Hector"]
    last_names = ["Smith", "Johnson", "Brown", "Williams", "Jones", "Miller", "Davis", "Wilson"]

    first = random.choice(first_names)
    last = random.choice(last_names)
    full_name=f"{first} {last}"
    print("Random Full Name-->", full_name)
    return full_name

def random_90_dob():
    year = random.randint(1930, 1939)
    month = random.randint(1, 12)
    day = random.randint(1, 28)  # safe for all months
    dob=f"{day:02d}-{month:02d}-{year:04d}"
    print("dob-->",dob)
    return dob

def random_area():
    areas = [
        "Chhawani", "Vigyan Nagar", "Kalpana Nagar", "RSM Nagar", "Indrapuri",
        "Shivpuri", "Kalyanpura", "Mahaveer Nagar", "Baran Road", "Bhanpura"
    ]
    random_area=random.choice(areas)
    print("Random Area-->", random_area)
    return random_area

def random_city():
    cities = [
        "Jaipur", "Jodhpur", "Udaipur", "Kota", "Bikaner",
        "Ajmer", "Alwar", "Bhilwara", "Sikar", "Barmer"
    ]
    city = random.choice(cities)
    print("Random City -->", city)
    return city

def random_state():
    states = [
        "Rajasthan", "Maharashtra", "Tamil Nadu", "Karnataka", "Gujarat",
        "Uttar Pradesh", "Bihar", "West Bengal", "Punjab", "Kerala"
    ]
    state = random.choice(states)
    print("Random State -->", state)
    return state

def random_password(length=10):
    password = "Token"+ "@" +str(random.randint(11111,99999))
    print("Password -->", password)
    return password

def random_mobile_number():
    # Indian mobile numbers usually start with 6,7,8,9
    first_digit = random.choice([6, 7, 8, 9])
    remaining_digits = ''.join([str(random.randint(0, 9)) for _ in range(9)])
    mob_no=str(first_digit) + remaining_digits
    print("Random_mobile_number -->", mob_no)
    return mob_no



if __name__ == "__main__":
    email = generate_random_email()
    full_name = generate_full_name()
    random_90_dob()
    random_area()
    random_city()
    random_state()
    random_password()
    random_mobile_number()

