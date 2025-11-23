class Animal:
    height = 90

    progress = 50


class pisik(Animal):
    progress = 40

    height = 50


class dog(Animal):
    progress = 65


cat = pisik()

dog = dog()

print(f"pisik's progress - {cat.progress} and pisik's height - {cat.height}")

print(f"dog's progress - {dog.progress} and dog's height - {dog.height}")
