#!/usr/bin/env python3

# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  ft_finally_block.py                               :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: cehenrot <cehenrot@student.42lyon.fr>     +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/26 14:23:41 by cehenrot        #+#    #+#               #
#  Updated: 2026/02/26 15:31:39 by cehenrot        ###   ########.fr        #
#                                                                           #
# ************************************************************************* #

def water_plants(plant_list: list) -> None:
    print("Opening watering system")
    for plant in plant_list:
        print(f"Watering {plant}")
        if "cactus" not in plant_list:
            raise NameError("Cannot water None - invalid plant!")


def test_watering_system() -> None:
    plant_list = ["tomato",
                  "lettuce",
                  "carrots",
                  "cactus"]
    print("=== Garden Watering System ===")
    try:
        water_plants(plant_list)
    except NameError as e:
        print(f"Error: {e}")
    finally:
        print("Closing watering system (cleanup)")
    print("Watering completed successfully!")


def main():
    test_watering_system()


if __name__ == "__main__":
    main()
