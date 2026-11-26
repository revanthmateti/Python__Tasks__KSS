try:
    while True:

        log = input("Enter user activity (or type exit): ")

        if log.lower() == "exit":
            break

        with open("log.txt", "a") as file:
            file.write(log + "\n")

        print("Log saved successfully")

except FileNotFoundError:
    print("File not found")

except PermissionError:
    print("Permission denied")

except Exception as e:
    print("Error:", e)

print("Logging completed")
