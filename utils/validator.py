def validate_input(user_input):

    # Remove extra spaces
    cleaned_input = user_input.strip()

    # Check if empty
    if cleaned_input == "":
        return False

    return True