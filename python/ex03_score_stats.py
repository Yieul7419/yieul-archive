# Initialize variables
score = 0
max_score = 0
total_score = 0
average_score = 0
scores = []

# Collect scores
while True:
    user_input = input("Enter a score (0-100) or 'q' to quit: ")

    if user_input == "q":
        break
    else:
        # Validate input
        try:
            user_input = int(user_input)
        except ValueError:
            print("Invalid input. Please enter a number.")
            continue
        else:
            if 0 <= user_input <= 100:
                scores.append(user_input)
            else:
                print("Score must be between 0 and 100.")
                continue

# Calculate statistics
if not scores:
    print("No scores entered.")
else:
    min_score = scores[0]
    for score in scores:
        total_score += score
        if score > max_score:
            max_score = score
        elif score < min_score:
            min_score = score

    average_score = total_score / len(scores)

    # Print results
    print(f"total_score: {total_score}")
    print(f"average_score: {average_score}")
    print(f"max_score: {max_score}")
    print(f"min_score: {min_score}")
