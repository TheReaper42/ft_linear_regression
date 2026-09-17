# ft_linear_regression

A linear regression project developed as part of the **42 curriculum**.

The goal of this project is to implement a simple linear regression model from scratch, without relying on machine learning libraries, and use **gradient descent** to learn the relationship between a car's mileage and its price.

## 📌 Project Overview

The model learns a linear relationship between:

* **Mileage (km)** — input feature
* **Price (€)** — target value

The resulting model has the form:

```text
price = θ₀ + θ₁ × mileage
```

where:

* `θ₀` is the intercept
* `θ₁` is the slope

The parameters are optimized using **gradient descent** to minimize the prediction error.

## 🧠 What I Learned

This project focuses on the fundamental concepts behind machine learning rather than using pre-built ML libraries.

Main concepts:

* Linear regression
* Gradient descent
* Cost functions
* Mean Squared Error (MSE)
* Feature normalization
* Model training
* Making predictions
* Saving and loading model parameters
* Data visualization

## 🛠️ Technologies

* **Python 3**
* **NumPy**
* **Matplotlib**
* **CSV**

No machine learning framework such as Scikit-learn is used to train the model.

## 📂 Project Structure

```text
ft_linear_regression/
├── data
|    └── data.csv
|
├── models
|    └── thetas.json
|
├── src
|    ├── config.py
|    ├── metrics.py
|    ├── model.py
|    ├── plot.py
|    ├── predict.py
|    ├── train.py
|    └── utils.py
|
└── README.md
```

> The exact file names may vary depending on the project implementation.

## ⚙️ How It Works

### 1. Data

The dataset contains two columns:

```text
km,price
240000,3650
139800,3800
...
```

The mileage is used as the input feature and the car price as the target.

### 2. Normalization

Before training, the mileage values are normalized to make gradient descent more stable and efficient.

A common normalization used in the project is:

```text
x_normalized = (x - mean) / standard_deviation
```

### 3. Prediction

For each training example, the model predicts:

```text
ŷ = θ₀ + θ₁x
```

### 4. Cost Function

The model evaluates its predictions using the Mean Squared Error:

```text
MSE = 1/n × Σ(ŷ - y)²
```

The goal of training is to minimize this error.

### 5. Gradient Descent

The parameters are progressively updated according to the gradients of the cost function:

```text
θ₀ := θ₀ - α × ∂J/∂θ₀
θ₁ := θ₁ - α × ∂J/∂θ₁
```

where `α` is the learning rate.

The process is repeated until the model converges.

## 🚀 Usage

### Train the model

Run:

```bash
python3 train.py
```

The training process reads the dataset, performs gradient descent and saves the learned parameters.

### Make a prediction

After training:

```bash
python3 predict.py
```

Enter the mileage of the car when prompted.

For example:

```text
Enter mileage: 150000
Estimated price: 4500.00
```

### Visualize the data

The project can also display the dataset and the resulting regression line:

```bash
python3 plot.py
```

## 📊 Example Result

After training, the model learns parameters similar to:

```text
θ₀ = 6290.9237
θ₁ = -107.3493
```

The negative slope represents the expected relationship in the dataset: as mileage increases, the estimated car price decreases.

The exact values can vary depending on the implementation, normalization and training parameters.

## 📈 Visualization

The regression model can be visualized by plotting the original data points together with the learned regression line.

```text
Price
  ^
  |
  |\
  | \
  |  \
  |   \
  |    \
  |     \
  +------------------> Mileage
```

## 🎯 Project Constraints

The main objective of the project is to understand how linear regression works internally.

The model is therefore implemented manually instead of using a ready-made implementation such as:

```python
sklearn.linear_model.LinearRegression
```

This makes it possible to understand the mathematics and optimization process behind a basic machine learning model.

## 🔑 Key Takeaways

Through this project, I implemented a complete machine learning workflow from scratch:

```text
Dataset
   ↓
Data preprocessing
   ↓
Normalization
   ↓
Linear model
   ↓
Gradient descent
   ↓
Parameter optimization
   ↓
Prediction
   ↓
Visualization
```

This project provided a practical introduction to **supervised learning, optimization and the mathematical foundations of machine learning**.

## 👤 Author

**Dmytro Zolotukhin**

42 Paris student

* GitHub: [TheReaper42](https://github.com/TheReaper42)
