from faker import Faker

faker = Faker()


class DataGenerator:

    @staticmethod
    def generate_user():
        return {
            "name": faker.name(),
            "email": faker.email(),
            "phone_number": faker.phone_number()
        }
