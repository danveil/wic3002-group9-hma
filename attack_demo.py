from client import create_payment, send_payment

# Create a legitimate signed payment
payment = create_payment("150.00")

# Attacker changes the amount
payment["amount"] = "1500.00"

print("ATTACK: Payment amount changed to RM1500.00")
send_payment(payment)