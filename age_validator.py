def validator_age(age):
    if age < 0 or age > 120:
        raise ValueError("Age must be between 0 and 120 (inclusive).")
    return age
if __name__ == "__main__":
    try:
        user_input = input("Please enter your age: ")
        age = int(user_input)
        validator_age(age)
        print(f"Age accepted! Your age is: {age}")
    except ValueError as e:
        if "invalide literal for int()" in str(e):
            print("Error: Please enter a valid whole number for age.")
        else:
            print(f"Error: {e}")