import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Create DataFrame
data = {
    "Category": ["Food", "Travel", "Shopping", "Food", "Bills"],
    "Amount": [200, 500, 300, 150, 400]
}

df = pd.DataFrame(data)

# Save to CSV
df.to_csv("expenses.csv", index=False)

while True:
    print("\n===== Expense Tracker =====")
    print("1. View All Expenses")
    print("2. Show Summary")
    print("3. Show Chart")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        print("\nExpenses:")
        print(df)

    elif choice == "2":
        total = np.sum(df["Amount"])
        average = np.mean(df["Amount"])
        maximum = np.max(df["Amount"])

        print("\n----- Summary -----")
        print("Total Expense:", total)
        print("Average Expense:", average)
        print("Highest Expense:", maximum)

    elif choice == "3":
        category_total = df.groupby("Category")["Amount"].sum()

        plt.bar(category_total.index, category_total.values)
        plt.title("Expense by Category")
        plt.xlabel("Category")
        plt.ylabel("Amount")
        plt.show()

    elif choice == "4":
        print("Thank You!")
        break

    else:
        print("Invalid Choice")
        