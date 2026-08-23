from model import estimate_price
from utils import load_thetas
import config


def main():
	"""
	Entry point for predicting car price.

	This function:
	1. Prompts the user for mileage
	2. Loads trained model parameters
	3. Computes and prints the estimated price
	"""
	try:
		mileage = float(input("Enter mileage: "))
	except ValueError:
		print("Invalid input. Please enter a number.")
		return

	theta0, theta1 = load_thetas(config.THETA_PATH)

	price = estimate_price(mileage, theta0, theta1)

	print(f"Estimated price: {price}")


if __name__ == "__main__":
	main()