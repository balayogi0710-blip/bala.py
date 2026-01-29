# ---------------------------------------------------------
# City Weather Data Analyzer
# ---------------------------------------------------------

import numpy as np
import pandas as pd

# ---------------------- USER-DEFINED EXCEPTION ----------------------
class InvalidTemperatureError(Exception):
    """Custom Exception for invalid temperature values."""
    pass


# ---------------------- PART (c): FUNCTIONS --------------------------

def calculate_average(temp_list):
    """Return average temperature."""
    return sum(temp_list) / len(temp_list) if temp_list else 0


def classify_temperature(temp=0):     # default argument
    """Return category label."""
    if temp < 20:
        return "Cold"
    elif 20 <= temp <= 35:
        return "Moderate"
    else:
        return "Hot"


def linear_search_temperature(temp_list, value):
    """Return index of temperature (if found)."""
    for i, t in enumerate(temp_list):
        if t == value:
            return i
    return -1


def selection_sort_temperatures(temp_list):
    """Sort temperatures using selection sort algorithm."""
    n = len(temp_list)
    for i in range(n - 1):
        min_idx = i
        for j in range(i + 1, n):
            if temp_list[j] < temp_list[min_idx]:
                min_idx = j
        temp_list[i], temp_list[min_idx] = temp_list[min_idx], temp_list[i]
    return temp_list


# ---------------------- MAIN CODE (a) I/O + VALIDATION -----------------------

try:
    city = input("Enter City Name: ")

    days = int(input("Enter Number of Days: "))

    temperatures = []

    print("\nEnter daily temperatures:")
    for d in range(1, days + 1):
        temp = float(input(f"Day {d}: "))

        # Validation using operators
        if not (-10 <= temp <= 60):
            raise InvalidTemperatureError(f"Temperature {temp} is out of valid range!")
        
        temperatures.append(temp)

    # Display entered data
    print("\n--- ENTERED DATA ---")
    print("City:", city)
    print("Temperatures:", temperatures)

# ---------------------- EXCEPTION HANDLING ----------------------
except InvalidTemperatureError as e:
    print("Error:", e)

except Exception as e:
    print("General Error:", e)

else:
    print("\nData entry completed successfully.")

finally:
    print("\nI/O operation finished.\n")


# ---------------------- PART (b) LIST PROCESSING ----------------------

# Average
avg_temp = calculate_average(temperatures)

# Maximum and Minimum manually (no max/min)
max_temp = temperatures[0]
min_temp = temperatures[0]

for t in temperatures:
    if t > max_temp:
        max_temp = t
    if t < min_temp:
        min_temp = t

# Count hot days
hot_days = 0
for t in temperatures:
    if t > 35:
        hot_days += 1

print("\n--- WEATHER SUMMARY ---")
print("Average Temperature:", avg_temp)
print("Maximum Temperature:", max_temp)
print("Minimum Temperature:", min_temp)
print("Hot Days Count:", hot_days)


# ---------------------- PART (c) LAMBDA + MAP + FILTER + ENUMERATE ----------------------

categories = list(map(lambda x: classify_temperature(x), temperatures))
hot_only = list(filter(lambda x: x > 35, temperatures))

print("\nTemperature Categories:", categories)
print("Hot Temperatures (filter):", hot_only)

print("\nEnumerated List:")
for index, value in enumerate(temperatures, start=1):
    print(f"Day {index}: {value}")


# ---------------------- PART (d) FILE HANDLING ----------------------

try:
    file = open("weather_report.txt", "w")
    file.write("----- WEATHER SUMMARY REPORT -----\n")
    file.write(f"City: {city}\n")
    file.write(f"Temperatures: {temperatures}\n")
    file.write(f"Average: {avg_temp}\n")
    file.write(f"Max: {max_temp}\n")
    file.write(f"Min: {min_temp}\n")
    file.write(f"Hot Days: {hot_days}\n")

except Exception as e:
    print("File Error:", e)

else:
    print("\nWeather summary saved to weather_report.txt")

finally:
    file.close()


# ---------------------- PART (e) NUMPY & PANDAS ----------------------

# Convert list → NumPy array
temp_array = np.array(temperatures)

print("\n--- NUMPY RESULTS ---")
print("Mean:", np.mean(temp_array))
print("Standard Deviation:", np.std(temp_array))
print("Maximum:", np.max(temp_array))
print("Minimum:", np.min(temp_array))

# Pandas DataFrame
df = pd.DataFrame({
    "Day": list(range(1, days + 1)),
    "City": [city] * days,
    "Temperature": temperatures,
    "Category": categories
})

df.to_csv("weather_data.csv", index=False)

print("\nData exported to weather_data.csv")
