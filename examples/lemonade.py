# Our Lemonade Robot


def robot_guess(temperature):
    # The robot's "magic multiplier" (we call this a Weight in Machine Learning)
    # Right now, the robot is just guessing a random multiplier of 0.1
    magic_multiplier = 0.125

    # The robot makes its guess!
    guess = temperature * magic_multiplier
    return guess


# Let's see what the robot guesses for 80 degrees
my_guess = robot_guess(80)

print("--- ROBOT's TURN ---")
print("Robot guesses:", my_guess, "cups of lemonade.")
print("The real answer was: 10 cups.")
print("Is the robot right or wrong?")
