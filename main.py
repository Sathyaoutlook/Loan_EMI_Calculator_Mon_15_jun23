print('6.This is the Loan Emi Calculator')


def calculate_emi(principal, annual_rate, tenure_months):
    monthly_rate = annual_rate / (12 * 100)
    emi = (principal * monthly_rate * ((1 + monthly_rate) ** tenure_months)) / (((1 + monthly_rate) ** tenure_months) - 1)
    return round(emi, 2)

def generate_schedule(principal, annual_rate, tenure_months):
    emi = calculate_emi(principal, annual_rate, tenure_months)
    balance = principal
    schedule = []

    print("\n=== EMI Payment Schedule ===\n")
    for month in range(1, tenure_months + 1):
        interest = round(balance * (annual_rate / (12 * 100)), 2)
        principal_paid = round(emi - interest, 2)
        balance = round(balance - principal_paid, 2)
        if balance < 0:
            balance = 0.0

        schedule.append((month, emi, interest, principal_paid, balance))
        print(f"Month {month}: EMI = ₹{emi} | Interest = ₹{interest} | Principal = ₹{principal_paid} | Balance = ₹{balance}")

    return schedule

if __name__ == "__main__":
    print("=== Loan EMI Calculator ===\n")
    try:
        principal = float(input("Enter loan amount (₹): "))
        annual_rate = float(input("Enter annual interest rate (%): "))
        tenure_months = int(input("Enter loan tenure (in months): "))

        generate_schedule(principal, annual_rate, tenure_months)
    except Exception as e:
        print(f"Error: {e}")
