from collections import namedtuple


Thing = namedtuple("Thing", ["name", "value", "weight"])


def get_config() -> dict:
    return {
        "population_size": 10,
        "things": [
            Thing("Laptop", 500, 2200),
            Thing("Headphones", 150, 160),
            Thing("Coffee Mug", 60, 350),
            Thing("Notepad", 40, 333),
            Thing("Water Bottle", 30, 192)
        ],
        "weight_limit": 3000,
        "fitness_limit": 740,
        "generation_limit": 100
    }
