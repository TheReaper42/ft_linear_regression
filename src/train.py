from model import train
from utils import load_data, save_thetas, normalize_data
from plot  import plot_data_and_model
from metrics import mean_squared_error
import config
import math


def main():
    """
    Main function to train linear regression model and plot results.

    Steps:
    1. Load dataset
    2. Normalize mileage data
    3. Train linear regression (gradient descent)
    4. Rescale theta values back to original mileage scale
    5. Save thetas to file
    6. Plot dataset and regression line
    """
    # Load data
    data = load_data(config.DATA_PATH)
    mileages = [x for x, _ in data]
    prices = [y for _, y in data]

    # Normalize mileages
    mileages_norm, mean, std_dev = normalize_data(mileages)
    normalized_data = list(zip(mileages_norm, prices))

    # Train model on normalized data
    theta0_norm, theta1_norm = train(
        normalized_data,
        config.LEARNING_RATE,
        config.ITERATIONS
    )

    # Rescale theta to original mileage scale
    theta1 = theta1_norm / std_dev
    theta0 = theta0_norm - theta1 * mean

    print("Training complete:")
    print(f"theta0 = {theta0}")
    print(f"theta1 = {theta1}")

    mse = mean_squared_error(data, theta0, theta1)
    print("\nModel evaluation:")
    print(f"MSE  = {mse}")
    print(f"RMSE = {math.sqrt(mse)}")


    # Save thetas
    save_thetas(theta0, theta1, config.THETA_PATH)

    # Plot results
    plot_data_and_model(mileages, prices, theta0, theta1, mean, std_dev)


if __name__ == "__main__":
    main()