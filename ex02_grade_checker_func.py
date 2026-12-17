# Input score

score = int(input("Enter your test score: "))


# Define get_grade

def get_grade(score):

    # Validate score

    if 0 <= score <= 100:

        # Calculate grade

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


# Display result

result = get_grade(score)

# Check error and print

if len(result) == 1:

    print("Grade: " + result)

else:
    print(result)