import random
names = [
    "Mr. Bean",
    "Shinchan",
    "Doraemon",
    "Donald Trump",
    "Iron Man",
    "Spider-Man",
    "Batman",
    "Superman",
    "Chhota Bheem",
    "Nobita",
    "Tom",
    "Jerry",
    "Jack Sparrow",
    "Santa Claus",
    "Pikachu",
    "Professor X",
    "Dr. Strange",
    "Hulk",
    "A talking potato",
    "A confused monkey",
    "A lazy panda",
    "A dancing penguin",
    "A flying cow",
    "A hungry dinosaur",
    "An angry robot",
    "A mysterious ghost",
    "A sleepy alien",
    "A rich beggar",
    "A crazy scientist",
    "A singing banana"
]

actions = [
    "Stole a rocket",
    "Married an alien",
    "Started a tea shop",
    "Challenged a lion to a dance battle",
    "Became a professional sleeper",
    "Ate 100 pizzas",
    "Started a fight with a robot",
    "Bought the entire moon",
    "Ran away with a dinosaur",
    "Became the Prime Minister of Mars",
    "Opened a school for monkeys",
    "Started singing in a courtroom",
    "Challenged Superman to a race",
    "Sold water to fish",
    "Learned cooking from a ghost",
    "Married a dinosaur",
    "Started dancing with aliens"
]

places = [
    "Inside a volcano",
    "On the planet Mars",
    "Under the ocean",
    "Inside a shopping mall",
    "At a dinosaur park",
    "On top of Mount Everest",
    "Inside a haunted house",
    "At a cricket stadium",
    "In a jungle full of monkeys",
    "Inside a spaceship",
    "At the bottom of a swimming pool",
    "In a ghost's bedroom",
    "On the Sun",
    "Inside a refrigerator",
    "At a secret alien headquarters",
    "Inside a washing machine",
    "At the North Pole"
]

while True:
    name = random.choice(names)
    action = random.choice(actions)
    place = random.choice(places)

    headline = f"breaking news:{name} {action} {place}!"
    print("\n" + headline)

    user_input = input("Do you want to generate another story? (yes/no): ").strip().lower()
    if user_input == "no":
        break
