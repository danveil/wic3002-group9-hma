from client import create_payment, send_payment

# Create one legitimate payment request
payment = create_payment("150.00")

print("\n--- First Request ---")
send_payment(payment)

print("\n--- Replaying Exact Same Request ---")
send_payment(payment)