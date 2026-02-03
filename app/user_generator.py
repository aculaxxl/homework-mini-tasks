from faker import Faker

def generate_users(count: int = 100):
    fake = Faker()
    yield [f"{fake.first_name()} {fake.email()}" for i in range(count)]


if __name__ == "__main__":
    generate_users(6)

