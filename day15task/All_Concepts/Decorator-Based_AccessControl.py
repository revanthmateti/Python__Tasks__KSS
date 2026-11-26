# Store user roles
roles = {
    "Rahul": "admin",
    "Priya": "user",
    "Amit": "manager"
}

# Decorator function
def check_role(required_role):

    def decorator(func):

        def wrapper(username):

            if roles.get(username) == required_role:
                func(username)
            else:
                print("Access Denied!")

        return wrapper

    return decorator


# Admin function
@check_role("admin")
def admin_page(username):
    print("Welcome to Admin Page", username)


# Manager function
@check_role("manager")
def manager_page(username):
    print("Welcome to Manager Page", username)


# User function
@check_role("user")
def user_page(username):
    print("Welcome to User Page", username)


# Calling functions
admin_page("Rahul")
manager_page("Amit")
user_page("Priya")

# Unauthorized access
admin_page("Priya")
