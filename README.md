# ⏳ Life in Weeks Calculator

## 📌 Project Overview

The Life in Weeks Calculator is a simple Python program that estimates how much time a person has left until the age of 90.

It collects the user's current age and calculates the estimated remaining time in days, weeks, and months.

The project demonstrates basic arithmetic operations, user input, type conversion, variables, and f-string formatting.

## 🚀 Features

- Accepts the user's current age.
- Calculates the remaining years until age 90.
- Estimates remaining time in days.
- Estimates remaining time in weeks.
- Estimates remaining time in months.
- Displays all results in a formatted message.

## 🧮 How It Works

The program uses 90 as the target age.

**Calculations:**

- Remaining years = 90 − Current Age
- Remaining days = Remaining Years × 365
- Remaining weeks = Remaining Years × 52
- Remaining months = Remaining Years × 12

### Example

If the user is 20 years old:

| Calculation | Result |
|---|---:|
| Remaining years | 70 |
| Remaining days | 25,550 |
| Remaining weeks | 3,640 |
| Remaining months | 840 |

*Note: These are estimates based on 365 days per year and 52 weeks per year.*

## 🛠️ Technologies & Concepts Used

- Python 3
- Variables
- User Input (`input()`)
- Type Conversion (`int()`)
- Arithmetic Operators (`-`, `*`)
- F-Strings
- Basic Mathematical Calculations

## 💻 How to Run

1. Clone the repository:

   ```bash
   git clone https://github.com/BlessingSparklez/100-days-challenge.git
   ```

2. Navigate to the project directory:

   ```bash
   cd 100-days-challenge
   ```

3. Run the program:

   ```bash
   python life_in_weeks.py
   ```

## 📚 What I Learned

Through this project, I practiced:

- Collecting user information using `input()`.
- Converting string input into integers.
- Performing arithmetic calculations using variables.
- Storing calculated values for reuse.
- Formatting multiple variables into readable output using f-strings.

## 🎯 100 Days of Python Challenge

This project is part of my **100 Days of Python Challenge**, where I am building practical projects and strengthening my Python programming fundamentals through consistent practice.

---

**Author:** Blessing Sparklez

**Programming Language:** Python 3

**Project:** Life in Weeks Calculator
