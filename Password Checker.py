import string
import getpass

def check_pwd():
    password = input("Enter Password: ")
    strength = 0
    remarks = ''
    lower_count = upper_count = num_count = special_count = 0

    min_length = 8
    if len(password) < min_length:
        print(f"Password must be at least {min_length} characters long.")
        return

    for char in list(password):
        if char in string.ascii_lowercase:
            lower_count += 1
        elif char in string.ascii_uppercase:
            upper_count +=1
        elif char in string.digits:
            num_count +=1
        else:
            special_count +=1

    if lower_count >= 1:
        strength +=1
    if upper_count >= 1:
        strength +=1
    if num_count >= 1:
        strength +=1
    if special_count>= 1:
        strength +=1

    if strength == 1:
        remarks = "Bad password!! Change ASAP"
    elif strength == 2:
        remarks = "Not a good password"
    elif strength == 3:
        remarks = "Weak password"
    elif strength == 4:
        remarks = "Strong password"

    print('Your password has:')
    print(f"{lower_count} lowercase characters")
    print(f"{upper_count} uppercase characters")
    print(f"{num_count} numeric characters")
    print(f"{special_count} special characters")

    print(f"Password Strength:{strength}")
    print(f"Hint: {remarks}")

def ask_pwd(another_pwd=False):
    while True:
        if another_pwd:
            choice = input('Do you want to enter another password? (y/n): ')
        else:
            choice = input('Do you want to check password strength? (y/n): ')
        if choice.lower() == 'y':
            return True
        elif choice.lower() == 'n':
            return False
        else:
            print('Invalid, Try Again')

if __name__ == '__main__':
    print('+++ welcome to PWD checker +++')
    another = True
    while another:
        check_pwd()
        another = ask_pwd(True)