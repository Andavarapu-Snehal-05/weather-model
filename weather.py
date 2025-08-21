# Function to calculate temperature based on a quadratic model
def temperature_modeling(a, b, c, time):
    return a * time**2 + b * time + c

# === 1. Hardcoded Input ===
print("=== Hard-coded Variables for Weather Modeling ===")
a_hardcoded, b_hardcoded, c_hardcoded = 0.1, 2, 10
time_hardcoded = 5  # Example time value
temp_hardcoded = temperature_modeling(a_hardcoded, b_hardcoded, c_hardcoded, time_hardcoded)
print(f"Temperature at time {time_hardcoded} hours: {temp_hardcoded:.2f}°C\n")

# === 2. Keyboard Input ===
print("=== Keyboard Input for Weather Modeling ===")
a_keyboard = float(input("Enter coefficient a: "))
b_keyboard = float(input("Enter coefficient b: "))
c_keyboard = float(input("Enter coefficient c: "))
time_keyboard = float(input("Enter time in hours: "))

temp_keyboard = temperature_modeling(a_keyboard, b_keyboard, c_keyboard, time_keyboard)
print(f"Temperature at time {time_keyboard} hours: {temp_keyboard:.2f}°C\n")

# === 3. File Input ===
print("=== Read from a File for Weather Modeling ===")
try:
    with open('weather.txt', 'r') as file:
        lines = file.readlines()
        a_file, b_file, c_file, time_file = map(float, lines[0].split())

    temp_file = temperature_modeling(a_file, b_file, c_file, time_file)
    print(f"Temperature at time {time_file} hours: {temp_file:.2f}°C\n")

except FileNotFoundError:
    print("Error: 'weather.txt' file not found.\n")
except ValueError:
    print("Error: Invalid data format in 'weather.txt'. Expected 4 numbers separated by spaces.\n")
