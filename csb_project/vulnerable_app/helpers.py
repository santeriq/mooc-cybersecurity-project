from time import time





# For the sake of simplicity, lets one add condition
# the password must be at least 10 charcters long.
def password_validation(password: str):
    if len(password) < 10:
        return False
    return True


def day_has_passed(unix_timestamp: int):
    time_delta = time() - unix_timestamp
    minutes = time_delta / 60
    hours = minutes / 60
    if hours >= 24:
        return True
    return False

def get_all_messages():
    return []