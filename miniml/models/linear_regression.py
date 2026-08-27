class LinearRegression:
    def __init__(self):
        # This is the "x" from your algebra equation!
        # In Machine Learning, we call it a "weight".
        self.weight = 0.0
        self.bias = 0.0

    def predict(self, temperature):
        # This is exactly your math: temperature * x
        guess = (temperature * self.weight) + self.bias
        return guess

    def fit(self, temperatures, answer):
        # we start with Learning rate (how bug of a step we take in the right direction)
        learning_rate = 0.0001
        # we start with 1000 iterations (how many times we will update our weight)
        for epoch in range(100000):
            for x, real_y in zip(temperatures, answer):

                # we make a guess using our cureent weight
                guess = self.predict(x)
                ## x means the temperature and y means the real answer
                # we calculate the error (how far off our guess was from the real answer)
                error = guess - real_y
                # we update our weight using the error and learning rate
                self.bias = self.bias - (0.01 * error)
                self.weight = self.weight - (x * learning_rate * error)
