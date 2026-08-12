import re #re is a libary in which we search special chracter
def check_password_strength(password):
    if len(password) < 8:
        return "password is too short"
    if not any(char.isdigit() for char in password):
        return "password is wrong that contain digits"
    if not any(char.isupper() for char in password):
        return "password is wrong that contain uppercase letters"
    if not any(char.islower() for char in password):
        return "password is wrong that contain lowercase letters"
    if not re.search(r'[!@#$%^&*(),.?":{}|<>]', password):
        return "Medium: Add special characters to make your password stronger."


    return "password is strong"

def check_password(password):
    print("welcome to the check_password tool")

    while True:
        password=input("enter your password(or type 'exit' to exit): ")
        if password == "exit":
            print("thank you for using this tool")
            break

        result = check_password_strength(password)
        print(result)
if __name__ == '__main__':
    check_password("")
