age = input("What is your current age? | ")

age_as_int = int(age)

years_remianing = 90 - age_as_int
days_remaining = years_remianing * 365
weeks_remaining = years_remianing * 52
months_remaining = years_remianing * 12

result = (f" You have {days_remaining} days, {weeks_remaining} weeks, and {months_remaining} months left")

print(result)