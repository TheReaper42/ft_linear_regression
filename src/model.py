def estimate_price(mileage, theta0, theta1):
	"""
	Estimate the price of a car based on mileage using a linear model.

	Args:
		mileage (float): The mileage of the car.
		theta0 (float): The intercept parameter of the model.
		theta1 (float): The slope parameter of the model.

	Returns:
		float: The estimated price.
	"""
	return theta0 + theta1 * mileage


def train(data, learning_rate, iterations):
	"""
	Train a linear regression model using gradient descent.

	Args:
		data (list of tuples): Dataset containing (mileage, price).
		learning_rate (float): Step size for gradient descent updates.
		iterations (int): Number of iterations to run the algorithm.

	Returns:
		tuple: Final values of theta0 and theta1.
	"""
	theta0 = 0
	theta1 = 0
	m = len(data)

	for _ in range(iterations):
		sum0 = 0
		sum1 = 0

		for mileage, price in data:
			error = estimate_price(mileage, theta0, theta1) - price
			sum0 += error
			sum1 += error * mileage

		tmp_theta0 = learning_rate * (1 / m) * sum0
		tmp_theta1 = learning_rate * (1 / m) * sum1

		theta0 -= tmp_theta0
		theta1 -= tmp_theta1

	return theta0, theta1