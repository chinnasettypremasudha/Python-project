class Authentication:
    def login(self):
        print("\n===== ADMIN LOGIN =====")
        username = input("Enter username: ").strip()
        password = input("Enter password: ")
        if username == "admin" and password == "1234":
            print("Login successful!")
            return True
        print("Invalid username or password.")
        return False
