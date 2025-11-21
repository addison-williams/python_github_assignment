# Welcome message
print("Welcome to my Python program!")

# Ask the user for input
hours = input("How many hours did you study today?")

# Convert the input into a numeric type
hours = float(hours)

# Estimate weekly study hours from a daily number
weekly_hours = hours * 7

# Display results
print(f"You are on track to study {weekly_hours} hours this week.")

# Simple error handling
try:
    hours = float(hours)
except ValueError:
    print("Please enter a valid number.")
    exit()