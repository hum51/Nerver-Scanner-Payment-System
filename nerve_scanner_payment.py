import random

class NerveScanner:
    def __init__(self, device_id):  
        self.device_id = device_id

    def scan(self):
        print("Step 1: Scanning nerves... Please wait.")
        scan_result = input("Enter nerve scan pattern (e.g., unique_scan_pattern_12345): ")
        print(f"Scan complete. Nerve pattern detected: {scan_result}")
        return scan_result


class PaymentProcessor:
    def __init__(self, gateway_key):  
        self.gateway_key = gateway_key

    def process_payment(self, amount, user_id):
        print(f"Step 4: Processing payment for {user_id}... Amount: ${amount}")
        payment_status = random.choice(["success", "failure"])  
        return payment_status


class UserAuthentication:
    def __init__(self):  
        self.users_db = {
            "user123": {"nerve_pattern": "unique_scan_pattern_12345", "balance": 200.0},
            "user456": {"nerve_pattern": "unique_scan_pattern_67890", "balance": 500.0}
        }

    def authenticate_user(self, scan_result, user_id):
        if user_id in self.users_db:
            if self.users_db[user_id]["nerve_pattern"] == scan_result:
                print(f"Step 2: User authenticated: {user_id}")
                return user_id, self.users_db[user_id]["balance"]
            else:
                print(f"Authentication failed. Step 2: Nerve pattern does not match for {user_id}.")
        else:
            print(f"Authentication failed. Step 2: User ID '{user_id}' not found.")
        return None, 0.0


class AmountGenerator:
    def __init__(self):  
        pass

    def generate_amount(self, user_balance):
        while True:
            try:
                amount = float(input(f"Enter the amount to be paid (Max: ${user_balance}): "))
                if amount <= user_balance and amount > 0:
                    print(f"Step 3: User entered amount: ${amount:.2f}")
                    return round(amount, 2)
                else:
                    print(f"Amount should be between 0 and {user_balance}. Please try again.")
            except ValueError:
                print("Invalid input. Please enter a valid number.")


def main():
    scanner = NerveScanner(device_id="scanner_001")
    payment_processor = PaymentProcessor(gateway_key="your_payment_gateway_key")
    auth_system = UserAuthentication()
    amount_generator = AmountGenerator()

    scan_result = scanner.scan()

    user_id = input("Enter your user ID (e.g., user123): ")
    user_id, balance = auth_system.authenticate_user(scan_result, user_id)

    if user_id:
        amount = amount_generator.generate_amount(balance)

        payment_status = payment_processor.process_payment(amount=amount, user_id=user_id)
        if payment_status == "success":
            print(f"Step 5: Payment of ${amount} from {user_id} successful!")
        else:
            print("Step 5: Payment failed.")
    else:
        print("Unable to authenticate user. Process terminated.")


if __name__ == "__main__":  
    main()