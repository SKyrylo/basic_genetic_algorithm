import argparse
import json
from pathlib import Path
from functools import partial
import importlib.util
from config_schema import ConfigSchema
from utils import run_evolution, generate_population, fitness_function, genome_to_things


def main(config):
    population, generations = run_evolution(
        populate_func=partial(
            generate_population,
            size=config.population_size,
            genome_length=len(config.things)
        ),
        fitness_func=partial(
            fitness_function,
            things=config.things,
            weight_limit=config.weight_limit,
        ),
        fitness_limit=config.fitness_limit,
        generation_limit=config.generation_limit
    )

    print(f"Number of Generations: {generations}")
    print(f"Optimal solution found: {genome_to_things(population[0], things=config.things)}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--config",
        default="config.py",
        help="Path to config file"
    )
    args = parser.parse_args()

    file_path = Path(args.config)
    spec = importlib.util.spec_from_file_location("dynamic_config", file_path)
    config_module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(config_module)

    if not hasattr(config_module, "get_config"):
        raise AttributeError(f"File '{args.config}' is missing the 'get_config' function!")
    
    config = config_module.get_config()
    config = ConfigSchema(**config)

    main(config)
