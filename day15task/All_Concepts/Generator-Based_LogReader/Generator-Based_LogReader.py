# Create sample log file
with open("logs.txt", "w") as file:
    file.write("INFO: Application started\n")
    file.write("ERROR: Database connection failed\n")
    file.write("INFO: User logged in\n")
    file.write("ERROR: File not found\n")
    file.write("ERROR: Database connection failed\n")


# Generator function
def read_logs():

    with open("logs.txt", "r") as file:

        for line in file:
            yield line


# Dictionary to count errors
error_count = {}

# Process logs
for log in read_logs():

    if "ERROR" in log:

        error_message = log.strip()

        if error_message in error_count:
            error_count[error_message] += 1
        else:
            error_count[error_message] = 1

print("Error Counts:")

for error, count in error_count.items():
    print(error, ":", count)
