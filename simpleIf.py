# Prompt the user for a score
score = input("Enter score between 0.0 and 1.0: ")

try:
    # Convert input to float
    s = float(score)
    
    # Check if score is within the valid range
    if s < 0.0 or s > 1.0:
        print("Error: Score out of range")
    else:
        # Determine the grade
        if s >= 0.9:
            print("Grade: A, Congratulations!!")
        elif s >= 0.8:
            print("Grade: B, Congratulations!")
        elif s >= 0.7:
            print("Grade: C, Good Job.")
        elif s >= 0.6:
            print("Grade: D, Can do better.")
        else:
            print("Grade: F, You're Capable don't quit.")

except ValueError:
    print("Error: Please enter a numeric value.")
