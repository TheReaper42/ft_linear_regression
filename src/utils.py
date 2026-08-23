import csv
import json


def load_data(filename):
	"""
	Load dataset from a CSV file.

	The CSV file must contain two columns:
	mileage and price.

	Args:
		filename (str): Path to the CSV file.

	Returns:
		list of tuples: List containing (mileage, price).
	"""
	data = []
	with open(filename, 'r') as f:
		reader = csv.reader(f)
		next(reader)
		for row in reader:
			data.append((float(row[0]), float(row[1])))
	return data


def save_thetas(theta0, theta1, filename):
	"""
	Save model parameters to a JSON file.

	Args:
		theta0 (float): Intercept parameter.
		theta1 (float): Slope parameter.
		max_mileage (float): Max mileage at the .scv file.
		filename (str): Path to the output file.
	"""
	with open(filename, 'w') as f:
		json.dump({
			"theta0": theta0, 
			"theta1": theta1
			}, f)


def load_thetas(filename):
	"""
	Load model parameters from a JSON file.

	If the file does not exist or is invalid,
	default values (0, 0) are returned.

	Args:
		filename (str): Path to the JSON file.

	Returns:
		tuple: theta0 and theta1.
	"""
	try:
		with open(filename, 'r') as f:
			data = json.load(f)
			return data["theta0"], data["theta1"]
	except:
		return 0, 0, 1
	

def normalize_data(mileages):
    """
    Normalize mileage data using mean and standard deviation.

    Args:
        mileages (list of float): List of mileage values.

    Returns:
        tuple:
            - normalized_mileages (list of float)
            - mean (float)
            - std_dev (float)
    """
    mean = sum(mileages) / len(mileages)
    std_dev = (sum((x - mean) ** 2 for x in mileages) / len(mileages)) ** 0.5
    normalized = [(x - mean) / std_dev for x in mileages]
    return normalized, mean, std_dev
