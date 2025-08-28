def get_user_data():
    import os
    aws_secret = "AKIA123456789SECRET"  # Hardcoded secret
    user_input = input("Enter math: ")
    result = eval(user_input)  # Insecure eval
    return result

print(get_user_data())
