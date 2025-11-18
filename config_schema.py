from pydantic import BaseModel
from collections import namedtuple


Thing = namedtuple("Thing", ["name", "value", "weight"])


class ConfigSchema(BaseModel):
    population_size: int
    things: list[Thing]
    weight_limit: int
    fitness_limit: int
    generation_limit: int=100
