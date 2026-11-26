import numpy as np
import pandas as pd
import time

# Create sample data file
with open("numbers.txt", "w") as file:
    file.write("10\n20\n30\n40\n50\n")


# Generator to read numbers
def read_numbers():

    with open("numbers.txt", "r") as file:

        for line in file:
            try:
                yield float(line.strip())

            except ValueError:
                print("Invalid data:", line.strip())


# Decorator to measure execution time
def calculate_time(func):

    def wrapper():

        start = time.time()

        result = func()

        end = time.time()

        print("Execution Time:", end - start)

        return result

    return wrapper


# Main processing function
@calculate_time
def process_data():

    numbers = []

    for num in read_numbers():
        numbers.append(num)

    # NumPy array
    arr = np.array(numbers)

    # Calculate mean and standard deviation
    mean = np.mean(arr)
    std = np.std(arr)

    # Create Pandas DataFrame
    df = pd.DataFrame({
        "Mean": [mean],
        "Standard Deviation": [std]
    })

    print("\nData Analysis:")
    print(df)

    return df


# Execute function
process_data()
