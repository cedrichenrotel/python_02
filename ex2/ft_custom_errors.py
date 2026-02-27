#!/usr/bin/env python3

# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  ft_custom_errors.py                               :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: cehenrot <cehenrot@student.42.fr>         +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/26 11:37:23 by cehenrot        #+#    #+#               #
#  Updated: 2026/02/27 16:26:37 by cehenrot        ###   ########.fr        #
#                                                                           #
# ************************************************************************* #

class GardenError(Exception):
    pass


class PlantError(GardenError):
    pass


class WaterError(GardenError):
    pass


def plant_health(user_log: str) -> None:
    if user_log == "wilting":
        raise PlantError("The tomato plant is wilting!")


def water_plant(days: int) -> None:
    if (days > 5):
        raise WaterError("Not enough water in the tank!")


def main():
    print("=== Custom Garden Errors Demo ===")
    print("\nTesting PlantError...")
    try:
        plant_health("wilting")
    except PlantError as e:
        print(f"Caught PlantError: {e}")
    print("\nTesting WaterError...")
    try:
        water_plant(6)
    except WaterError as e:
        print(f"Caught WaterError: {e}")
    print("\nTesting catching all garden errors...")
    tests = [lambda:plant_health("wilting"),
             lambda:water_plant(6)]
    for test in tests:
        try:
            test()
        except GardenError as e:
            print(f"Caught a garden error: {e}")
    print("\nAll custom error types work correctly!")


if __name__ == "__main__":
    main()
