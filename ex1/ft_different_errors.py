#!/usr/bin/env python3

# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  ft_different_errors.py                            :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: cehenrot <cehenrot@student.42lyon.fr>     +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/02/25 17:44:09 by cehenrot        #+#    #+#               #
#  Updated: 2026/02/26 11:34:17 by cehenrot        ###   ########.fr        #
#                                                                           #
# ************************************************************************* #
def garden_operations() -> None:
    print("=== Garden Error Types Demo ===")
    print("\nTesting ValueError...")
    try:
        int('abc')
    except ValueError:
        print("Caught ValueError: invalid literal for int()")

    print("\nTesting ZeroDivisionError...")
    try:
        5 / 0
    except ZeroDivisionError:
        print("Caught ZeroDivisionError: division by "
              "zero")

    print("\nTesting FileNotFoundError...")
    try:
        open("missing.txt", 'r')
    except FileNotFoundError:
        print("Caught FileNotFoundError: No such file 'missing.txt'")

    print("\nTesting FileNotFoundError...")
    try:
        garden = {"Oak": 5}
        print(garden["missing_plant"])
    except KeyError:
        print("Caught KeyError: 'missing_plant'")

    print("\nTesting multiple errors together...")
    try:
        int('abc')
        5 / 0
    except (ZeroDivisionError, ValueError, FileNotFoundError, KeyError):
        print("Caught an error, but program continues!")

    print("\nAll error types tested successfully!")


def test_error_types() -> None:
    garden_operations()


def main():
    test_error_types()


if __name__ == "__main__":
    main()
