def withdraw(balance, amount):
    if amount < 0:
        raise ValueError("Amount cannot be negative")

    if amount > balance:
        raise ValueError("Insufficient balance")

    return balance - amount


try:
    balance = float(input())
    amount = float(input())

    print(withdraw(balance, amount))

except ValueError as exc:
    # Catch the specific expected error.
    print(f"Error: {exc}")
