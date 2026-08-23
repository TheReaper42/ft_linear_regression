def mean_squared_error(data, theta0, theta1):
	"""
	Compute Mean Squared Error (MSE) for a dataset.

	Args:
		data (list of tuples): List of (mileage, price).
		theta0 (float): Intercept parameter.
		theta1 (float): Slope parameter.

	Returns:
		float: Mean Squared Error.
	"""
	m = len(data)
	total_error = 0

	for mileage, price in data:
		prediction = theta0 + theta1 * mileage
		error = prediction - price
		total_error += error ** 2

	return total_error / m