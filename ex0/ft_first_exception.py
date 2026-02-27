#!/usr/bin/env python3

# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  ft_first_exception.py                             :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: cehenrot <cehenrot@student.42.fr>         +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/25 12:01:39 by cehenrot        #+#    #+#               #
#  Updated: 2026/02/25 14:34:27 by cehenrot        ###   ########.fr        #
#                                                                           #
# ************************************************************************* #

def check_temperature(temp_str: str) -> None:

    try:
        temp = int(temp_str)
    except ValueError:
        print("Error: 'abc' is not a valid number")
        return

    try:
        if temp < 0:
            raise ValueError(f"{temp_str}°C is too cold for plants (min 0°C)")
        elif temp > 40:
            raise ValueError(f"{temp_str}°C is too hot for plants (max 40°C)")
        else:
            print(f"Temperature {temp_str}°C is perfect for plants!")
    except ValueError as error:
        print(f"Error: {error}")


def test_temperature_input():
    print("=== Garden Temperature Checker ===")
    print()
    print("Testing temperature: 25")
    check_temperature('25')
    print()
    print("Testing temperature: abc")
    check_temperature('abc')
    print()
    print("Testing temperature: 100")
    check_temperature('100')
    print()
    print("Testing temperature: -50")
    check_temperature('-50')
    print()
    print("All tests completed - program didn't crash!")


def main():
    test_temperature_input()


if __name__ == "__main__":
    main()
