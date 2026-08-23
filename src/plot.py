import matplotlib.pyplot as plt
from model import estimate_price

def plot_data_and_model(mileages, prices, theta0, theta1, mean, std_dev):
    """
    Plot the dataset and the regression line on real mileage scale.

    Args:
        mileages (list of float): Original mileage values.
        prices (list of float): Prices corresponding to mileages.
        theta0 (float): Intercept (scaled back to real units).
        theta1 (float): Slope (scaled back to real units).
        mean (float): Mean of original mileage data.
        std_dev (float): Standard deviation of original mileage data.
    """
    plt.scatter(mileages, prices, label="Data")

    x_vals = [min(mileages), max(mileages)]
    y_vals = [theta0 + theta1 * x for x in x_vals]

    plt.plot(x_vals, y_vals, color="red", label="Regression line")
    plt.xlabel("Mileage")
    plt.ylabel("Price")
    plt.title("Car Price Prediction")
    plt.legend()
    plt.grid(True)
    plt.show()