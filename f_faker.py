from faker import Faker


def faker_person():
    """faker: генерує вигадану людину."""
    fake = Faker("uk_UA")
    return {"name": fake.name(), "address": fake.address(), "age": fake.random_int(18, 60)}
