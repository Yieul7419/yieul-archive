# Input score
score = int(input("Enter your test score: "))


# Return letter grade for valid scores
def get_grade(score):
    if 0 <= score <= 100:
        if score >= 90:
            return "A"
        elif score >= 80:
            return "B"
        elif score >= 70:
            return "C"
        else:
            return "F"
    else:
        return "Error"


# Get grade and print result
result = get_grade(score)

if len(result) == 1:
    print("Grade: " + result)
else:
    print(result)
