import random
import string


def generate_password(length):
    characters = string.ascii_letters + string.digits
    return "".join(random.choice(characters) for _ in range(length))


def main():
    print("===== RANDOM PASSWORD GENERATOR =====")

    while True:
        try:
            length = int(input("Enter password length: "))

            if length <= 0:
                print("Please enter a positive number.")
                continue

            password = generate_password(length)
            print(f"Generated Password: {password}")

            again = input("Generate another password? (y/n): ").strip().lower()
            if again != "y":
                print("Thank you for using the Password Generator!")
                break

        except ValueError:
            print("Please enter a valid number.")


if __name__ == "__main__":
    main()
