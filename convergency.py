import math
import unittest
# 1. LENGTH CONVERSION
def convert_length(value, from_unit, to_unit):
    units = {
        "km": 1000,
        "m": 1,
        "cm": 0.01,
        "inch": 0.0254
    }

    if from_unit not in units or to_unit not in units:
        raise ValueError("Unknown length unit")

    return value * units[from_unit] / units[to_unit]


# 2. WEIGHT CONVERSION
def convert_weight(value, from_unit, to_unit):
    units = {
        "kg": 1,
        "g": 0.001,
        "lb": 0.45359237
    }

    if from_unit not in units or to_unit not in units:
        raise ValueError("Unknown weight unit")

    return value * units[from_unit] / units[to_unit]


# 3. TEMPERATURE CONVERSION
def convert_temperature(value, from_unit, to_unit):
    units = ["c", "f", "k"]

    if from_unit not in units or to_unit not in units:
        raise ValueError("Unknown temperature unit")

    # Convert to Celsius
    if from_unit == "c":
        celsius = value
    elif from_unit == "f":
        celsius = (value - 32) * 5 / 9
    else:
        celsius = value - 273.15

    # Check absolute zero
    if celsius < -273.15:
        raise ValueError("Temperature below absolute zero is not allowed")

    # Convert Celsius to target unit
    if to_unit == "c":
        return celsius
    elif to_unit == "f":
        return (celsius * 9 / 5) + 32
    else:
        return celsius + 273.15


# 4. MAIN PROGRAM
def main():
    print("===== SMART UNIT CONVERTER =====")

    while True:
        try:
            print("\nSelect Conversion Category:")
            print("1. Length")
            print("2. Weight")
            print("3. Temperature")
            print("4. Quit")

            choice = input("Enter your choice: ").strip()

            if choice == "4":
                print("Thank you for using Unit Converter!")
                break

            if choice not in ["1", "2", "3"]:
                print("Invalid choice! Please try again.")
                continue

            if choice == "1":
                print("Units: km, m, cm, inch")
                convert = convert_length

            elif choice == "2":
                print("Units: kg, g, lb")
                convert = convert_weight

            else:
                print("Units: C, F, K")
                convert = convert_temperature

            from_unit = input("From unit: ").strip().lower()
            to_unit = input("To unit: ").strip().lower()

            value = float(input("Enter value: "))

            if not math.isfinite(value):
                print("Error: Enter a finite number.")
                continue

            result = convert(value, from_unit, to_unit)

            print("Converted Result:", round(result, 4), to_unit)

        except ValueError as e:
            print("Error:", e)

        except (EOFError, KeyboardInterrupt):
            print("\nProgram stopped.")
            break

        try:
            again = input(
                "\nDo you want to convert again? (yes/no): "
            ).strip().lower()

            if again not in ["yes", "y"]:
                print("Thank you!")
                break

        except (EOFError, KeyboardInterrupt):
            print("\nProgram stopped.")
            break


# 5. UNIT TESTING
class TestUnitConverter(unittest.TestCase):

    def test_length(self):
        self.assertAlmostEqual(
            convert_length(1, "km", "m"), 1000
        )

    def test_weight(self):
        self.assertAlmostEqual(
            convert_weight(1, "kg", "g"), 1000
        )

    def test_temperature(self):
        self.assertAlmostEqual(
            convert_temperature(100, "c", "f"), 212
        )

    def test_fahrenheit_to_celsius(self):
        self.assertAlmostEqual(
            convert_temperature(32, "f", "c"), 0
        )

    def test_kelvin_to_celsius(self):
        self.assertAlmostEqual(
            convert_temperature(273.15, "k", "c"), 0
        )

    def test_invalid_length_unit(self):
        with self.assertRaises(ValueError):
            convert_length(10, "abc", "m")

    def test_invalid_weight_unit(self):
        with self.assertRaises(ValueError):
            convert_weight(10, "kg", "xyz")

    def test_below_absolute_zero(self):
        with self.assertRaises(ValueError):
            convert_temperature(-1, "k", "c")

    def test_invalid_temperature_unit(self):
        with self.assertRaises(ValueError):
            convert_temperature(100, "x", "c")


# 6. PROGRAM EXECUTION
if __name__ == "__main__":
    main()