# 📘 Linear Regression — Technical Documentation

## 1. Overview
`LinearRegression` is a supervised learning algorithm that models the linear relationship between one or more input features `x` and a continuous scalar target `y`.

---

## 2. Mathematical Formulation

### Hypothesis (Forward Pass)
   y_pred = (weight * x) + bias

### Objective Function (Mean Squared Error)
   Loss = (1 / 2m) * sum((y_pred_i - y_i)^2)

### Gradients (Backward Pass)
   dL/d_weight = (1 / m) * sum((y_pred_i - y_i) * x_i)
   dL/d_bias   = (1 / m) * sum(y_pred_i - y_i)

### Optimization (Gradient Descent)
   weight = weight - (lr_weight * dL/d_weight)
   bias   = bias   - (lr_bias   * dL/d_bias)

---

## 3. Class API Specification

### Class: `LinearRegression`
Module: `miniml.models.linear_regression`

#### Attributes
* `weight` (float): The learned multiplier (slope parameter). Initialized to `0.0`.
* `bias` (float): The learned intercept parameter. Initialized to `0.0`.

#### Methods
* `fit(temperatures, real_answers)`:
  * **Description**: Trains the model parameters using Gradient Descent over the training dataset.
  * **Parameters**:
    * `temperatures` (list / array): Training input values (X).
    * `real_answers` (list / array): True continuous target values (y).
  * **Returns**: `None`

* `predict(temperature)`:
  * **Description**: Computes predicted continuous target using the learned weight and bias.
  * **Parameters**:
    * `temperature` (float / int): Input feature value.
  * **Returns**: `float`: Predicted target value.

---

## 4. Complexity Analysis
* **Training Time Complexity**: `O(epochs * n_samples)`
* **Inference Time Complexity**: `O(1)` per sample
* **Space Complexity**: `O(1)` (stores only scalar weight and bias)
