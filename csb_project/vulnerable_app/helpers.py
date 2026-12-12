





# For the sake of simplicity, lets one add condition
# the password must be at least 10 charcters long.
def password_validation(password: str):
    if len(password) < 10:
        return False
    return True
