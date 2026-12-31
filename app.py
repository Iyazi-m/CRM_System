
from database import create_table, add_customer

# Create the customer table
create_table()

# Add a test customer
add_customer(
    "John Smith",
    "john@gmail.com",
    "0712345678",
    "ABC Company"
)

print("Customer added successfully!")


from database import create_table, get_customers

# Create the customer table
create_table()

# Retrieve customers
customers = get_customers()

# Display customers
for customer in customers:
    print(customer)
