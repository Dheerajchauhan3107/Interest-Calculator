print("=" * 40)
print("      SIMPLE INTEREST CALCULATOR")
print("=" * 40)

# User Input
principal = float(input("Enter Principal Amount: "))
rate = float(input("Enter Rate of Interest (%): "))
time = float(input("Enter Time (in years): "))

# Simple Interest Calculation
simple_interest = (principal * rate * time) / 100

# Total Amount
total_amount = principal + simple_interest

print("\n" + "=" * 40)
print(f"Principal Amount : {principal}")
print(f"Rate of Interest : {rate}%")
print(f"Time             : {time} years")
print("-" * 40)
print(f"Simple Interest  : {simple_interest}")
print(f"Total Amount     : {total_amount}")
print("=" * 40)