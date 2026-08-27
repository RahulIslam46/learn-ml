# 🧠 MiniML — Machine Learning From Scratch in Python

MiniML is a clean, dependency-minimal machine learning library built from first principles in pure Python. Every algorithm is derived mathematically, coded from scratch, tested with automated suites, and compared against industry benchmarks (scikit-learn).

---

## 📁 Repository Structure

```
MiniML/
├── miniml/
│   ├── models/           # Core ML algorithms (Linear, Logistic, Trees, etc.)
│   ├── preprocessing/    # Scalers & Encoders
│   ├── metrics/          # Accuracy, MSE, Precision, Recall, F1
│   ├── optimizers/       # SGD, Momentum, Adam
│   └── utils/            # Data loaders, train-test-split
├── tests/                # Automated pytest suite
├── examples/             # Interactive demo scripts
├── benchmarks/           # Speed & accuracy benchmarks vs scikit-learn
├── docs/                 # Technical API & math derivations
├── what_i_learned.md     # Engineering & math learning log
└── next_steps.md         # Phase roadmap & next tasks
```

---

## ⚡ Quickstart

```python
import sys
sys.path.append(".")

from miniml.models.linear_regression import LinearRegression

# 1. Initialize model
model = LinearRegression()

# 2. Train on data
X_train = [0, 10]
y_train = [10, 20]
model.fit(X_train, y_train)

# 3. Predict on unseen data
prediction = model.predict(20)
print(f"Prediction: {prediction}")  # Output: 30.0
```

---

## 🚦 Roadmap & Status

- [x] **Phase 0: Scaffolding** — Project structure, git, virtual environment
- [x] **Phase 1: Linear Regression** — Hypothesis, MSE loss, Gradient Descent
- [ ] **Phase 2: Logistic Regression** — Sigmoid activation, Binary Cross-Entropy
- [ ] **Phase 3: K-Nearest Neighbors (KNN)** — Distance metrics & lazy learning
- [ ] **Phase 4: Decision Tree** — Entropy, Information Gain, recursive binary splits
- [ ] **Phase 5: Random Forest** — Bootstrap aggregation & feature subsampling
- [ ] **Phase 6: K-Means Clustering** — Unsupervised centroid convergence
- [ ] **Phase 7: Neural Network** — Multilayer perceptron with backpropagation
- [ ] **Phase 8: Preprocessing & Optimizers** — StandardScaler, SGD with momentum
- [ ] **Phase 9: Evaluation Metrics** — Precision, Recall, F1, R2
- [ ] **Phase 10: Real-World App** — Student Performance Predictor (FastAPI + React)
- [ ] **Phase 11: Benchmark vs Scikit-Learn** — Speed, memory, and accuracy comparison
