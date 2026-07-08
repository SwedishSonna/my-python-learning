def add(a, b):
	"""Return the sum of two numbers.

	Works for ints and floats (and other types that support `+`).
	"""
	return a + b


if __name__ == "__main__":
	import argparse

	parser = argparse.ArgumentParser(description="Add two numbers.")
	parser.add_argument("a", type=float, help="First number")
	parser.add_argument("b", type=float, help="Second number")
	args = parser.parse_args()

	result = add(args.a, args.b)
	# Print as integer when inputs are integers
	if result.is_integer():
		print(int(result))
	else:
		print(result)

