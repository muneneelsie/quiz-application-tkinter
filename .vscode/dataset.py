import numpy as np

filename = "your_dataset.csv"  # Replace with your actual CSV file name

with open(filename, "r") as file:
    # Step 2: Load data from the CSV file into a NumPy array
    # Adjust 'delimiter' if needed and use 'skip_header=1' if there are column titles
    data = np.genfromtxt(
        file, delimiter=",", skip_header=1, dtype=float, filling_values=0
    )

loan_amounts = data[:, -1]

mean_value = np.mean(loan_amounts)
median_value = np.median(loan_amounts)
std_dev = np.std(loan_amounts)

print(f"Mean Loan Amount: {mean_value:.2f}")
print(f"Median Loan Amount: {median_value:.2f}")
print(f"Standard Deviation: {std_dev:.2f}")