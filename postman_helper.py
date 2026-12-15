
import json
from client import create_payment

# Generate a valid signed payment request
payment = create_payment("150.00")

# Print JSON for Postman
print(json.dumps(payment, indent=4))
