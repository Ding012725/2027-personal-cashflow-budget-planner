def calc(income, fixed, variable):
    savings = income - fixed - variable
    rate = (savings / income * 100) if income > 0 else 0
    print(f"Monthly Net Savings: ${savings:,.2f} | Savings Rate: {rate:.1f}%")
if __name__ == "__main__":
    calc(5000, 2200, 1100)
