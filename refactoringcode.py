
# Constants
DISCOUNT_RATE = 10
DISCOUNT_LIMIT = 50000

# Function to calculate student fee
def calculate_fee(student_name, credit_hours, fee_per_hour):
    total_fee = credit_hours * fee_per_hour

    if total_fee > DISCOUNT_LIMIT:
        discount = total_fee * DISCOUNT_RATE / 100
    else:
        discount = 0

    final_fee = total_fee - discount

    print(student_name, credit_hours, fee_per_hour,
          total_fee, discount, final_fee)


# Calculate fees for students
calculate_fee("Ali", 4, 15000)
calculate_fee("Sara", 3, 18000)
calculate_fee("Omar", 2, 12000)
