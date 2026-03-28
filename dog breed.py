class Dog:
    species = "mammal"

    def __init__(self, name, breed):
        self.name = name
        self.breed = breed

dog1 = Dog("Max", "Golden Retriever")
dog2 = Dog("Bella", "German Shepherd")

print(f"Dog 1: Name: {dog1.name}, Breed: {dog1.breed}, Species: {dog1.species}")
print(f"Dog 2: Name: {dog2.name}, Breed: {dog2.breed}, Species: {dog2.species}")
