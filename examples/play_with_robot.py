# 1. We bring in our Blueprint from the folder we made
import sys

sys.path.append(".")  # Add the path to the miniml folder
from miniml.models.linear_regression import LinearRegression

# 2. We use the blueprint to BUILD a real robot! Let's name him 'Robo'
robo = LinearRegression()
# Training Data
teperature = [80, 90]
real_answer = [10, 20]
print("--- ROBOT's TURN ---")
print("Robo's current weight is:", robo.weight)
# 3. We teach Robo the magic algebra number YOU figured out (0.125)
robo.fit(teperature, real_answer)
print("Robo's new weight is:", robo.weight)
print("Robo prediction ", robo.bias)

# 4. We ask Robo to use his 'predict' superpower for a 100 degree day!
answer = robo.predict(100)

print("--- ROBOT's PREDICTION ---")

print("Robo's Prediction of 100 Degree Day Lemonade Sales is:", answer)

print("Robo says: I predict we will sell", answer, "cups of lemonade!")
