# Initialize variables

score = 0
max_score = 0
total_score = 0
average_score = 0
scores = []


# Collect scores

while True:

    user_input = input("Enter a score (0-100) or 'q' to quit: ")

    ## Exit loop on "q"

    if user_input == "q":

        break

    ## Check for errors

    else:

        ### Verify numeric input

        try:

            user_input = int(user_input)

        except ValueError:

            print("Invalid input. Please enter a number.")
            continue

        ### Check score range (0-100)

        else:

            ### Add score to list

            if 0 <= user_input <= 100:

                scores.append(user_input)

            else:

                print("Score must be between 0 and 100.")
                continue

# Calculate statistics

## Check if score list is empty

if not scores:

    ### Print empty notice

    print("No scores entered.")

## Compute stats when scores exist

else:

    ### Set initial min score

    min_score = scores[0]

    ### Loop through all scores

    for score in scores:

        #### Add score to total

        total_score += score

        #### Update max score

        if score > max_score:

            max_score = score
            pass

        #### Update min score

        elif score < min_score:

            min_score = score
            pass

    ### Calculate average score

    average_score = total_score / len(scores)

    ### Print results

    print(f"total_score: {total_score}")
    print(f"average_score: {average_score}")
    print(f"max_score: {max_score}")
    print(f"min_score: {min_score}")