#!/usr/bin/env python3

# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  ft_garden_management.py                           :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: cehenrot <cehenrot@student.42.fr>         +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/27 07:44:13 by cehenrot        #+#    #+#               #
#  Updated: 2026/02/27 16:53:18 by cehenrot        ###   ########.fr        #
#                                                                           #
# ************************************************************************* #

class GardenError(Exception):
    pass


class WaterError(GardenError):
    pass


class SunlightError(GardenError):
    pass


class GardenManager():
    def __init__(self):
        self.plant_list = []

    def add_plant(self, name: str) -> None:
        if name == "":
            raise GardenError("Plant name cannot be empty!")
        self.plant_list.append(name)
        print(f"Added {name} successfully")

    def water_plants(self) -> None:
        print("Opening watering system")
        try:
            for plant in self.plant_list:
                print(f"Watering {plant} - success")
                if not plant:
                    raise WaterError("Cannot water None - invalid "
                                     "plant!")
        except WaterError as e:
            print(f"Error: {e}")
        finally:
            print("Closing watering system (cleanup)")

    def check_plant_health(self, name, water_level: int,
                           sunlight_hours: int) -> None:
        if name == "":
            raise GardenError("Plant name cannot be empty!")
        if water_level > 10:
            raise WaterError(f"Water level {water_level} is too high "
                             "(max 10)")
        if water_level < 1:
            raise WaterError(f"Water level {water_level} is too low "
                             "(min 1)")
        if sunlight_hours < 2:
            raise SunlightError(f"Sunlight hours {sunlight_hours} is too low "
                                "(min 2)")
        if sunlight_hours > 12:
            raise SunlightError(f"Sunlight hours {sunlight_hours} is too high "
                                "(max 12)")
        print(f"{name}: healthy (water: {water_level}, sun: "
              f"{sunlight_hours})")


def test_garden_management() -> None:
    manager = GardenManager()
    print("=== Garden Management System ===")
    print("\nAdding plants to garden...")
    try:
        manager.add_plant("carrot")
        manager.add_plant("lettuce")
        manager.add_plant(None)
    except (GardenError) as e:
        print(f"Error adding plant: {e}")

    print("\nWatering plants...")
    manager.water_plants()

    print("\nChecking plant health...")
    try:
        manager.check_plant_health("carrot", 5, 8)
        manager.check_plant_health("lettuce", 12, 8)
    except (WaterError, SunlightError) as e:
        print(f"Error checking lettuce: {e}")

    print("\nTesting error recovery...")
    try:
        manager.check_plant_health("lettuce", 12, 8)
    except (WaterError, SunlightError) as e:
        print(f"Caught GardenError: {e}")
        print("System recovered and continuing...")

    print("\nGarden management system test complete!")


def main():
    test_garden_management()


if __name__ == "__main__":
    main()
