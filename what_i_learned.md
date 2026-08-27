# 🧠 What I Learned: Building Linear Regression from Scratch

A summary of everything discovered while building a Machine Learning model from scratch in Python.

---

## 1. What is Machine Learning?
Instead of hardcoding rules with `if/else` statements, Machine Learning allows the computer to find patterns in data by following a 3-step cycle:
1. **Guess (Predict):** Make an initial prediction using current weights.
2. **Check Mistake (Loss):** Calculate how far off the guess was from reality:
   error = guess - real_answer
3. **Learn (Adjust):** Nudge the weights in the direction that reduces the error.

---

## 2. The Model: Linear Equation
For linear regression, the formula is a straight line:

   y = (weight * x) + bias

* **weight (w):** The multiplier (slope). Tells how strongly the input x influences y.
* **bias (b):** The baseline starting offset (intercept).

---

## 3. Calculus Derivation (dL/dw and dL/db)

### Loss Function (Mean Squared Error for one point)
   Loss = 0.5 * (guess - real_answer)^2

### Guess Formula
   guess = (weight * x) + bias

### Chain Rule for Weight:
   dL/dw = (dL/d_guess) * (d_guess/dw)

   1. dL/d_guess = (guess - real_answer) = error
   2. d_guess/dw = x

   dL/dw = error * x

### Chain Rule for Bias:
   dL/db = (dL/d_guess) * (d_guess/db)

   1. dL/d_guess = error
   2. d_guess/db = 1

   dL/db = error * 1 = error

---

## 4. Gradient Descent Update Rules

To minimize the loss, we step in the opposite direction of the gradient:

   weight_new = weight_old - (learning_rate * dL/dw)
              = weight_old - (learning_rate * error * x)

   bias_new   = bias_old - (learning_rate * dL/db)
              = bias_old - (learning_rate * error)

---

## 5. Real Bugs & Engineering Discoveries

### 💥 Discovery 1: Exploding Gradients & Sign Errors
* If the update has a flipped sign (adding when we should subtract), each correction makes the error worse.
* In just a few iterations, weights explode exponentially to `-inf` or `-8.7e+213`.

### 🏎️ vs 🐌 Discovery 2: The Snail vs. Sports Car Problem
* When input x is large (e.g. x = 85):
  * Weight update step: lr * error * 85  (85x faster!)
  * Bias update step:   lr * error * 1   (85x slower!)
* Because bias needed to travel all the way from 0 to -70, but took tiny steps, it got left behind.
* **Solution:** Giving bias a bigger learning rate (e.g. 0.01 vs 0.0001) or applying Feature Scaling allows both to reach the exact target (weight = 1.0, bias = -70.0).
