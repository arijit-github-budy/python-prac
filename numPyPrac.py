import numpy as np

arr_1d = np.array([1, 2, 3, 4, 5])
print(arr_1d)

arr_2d = np.array([[1, 2, 3], [4, 5, 6]])
print(arr_2d[1])
print(arr_2d[1, 2])  # Accessing element at row 1, column 2
print(arr_2d[:, 1])  # Accessing all rows, column 1
print(arr_2d)

py_list = [1, 2, 3, 4, 5]
print("Python lists multidimensional:", py_list * 2)

np_array = np.array(py_list)
print("NumPy array multidimensional:", np_array * 2)

result_list = [x * 2 for x in range(100)]
print("Python list comprehension:", result_list)

result_array = np.arange(100) * 2
print("NumPy array comprehension:", result_array)

zeros = np.zeros((3, 3))
print("Zeros array:\n", zeros)

ones = np.ones((2, 4))
print("Ones array:\n", ones)

full = np.full((2, 3), 7)
print("Full array:\n", full)

random_array = np.random.random((3, 3))
print("Random array:\n", random_array)

vector_a = np.array([1, 2, 3])
vector_b = np.array([4, 5, 6])
dot_product = np.dot(vector_a, vector_b)
print("Dot product:", dot_product)

matrix_a = np.array([[1, 2, 5], [3, 4, 9]])
matrix_b = np.array([[5, 6, 2], [7, 8, 3]])
# matrix_product = np.dot(matrix_a, matrix_b)
# print("Matrix product:\n", matrix_product)
print("Element-wise product:\n", matrix_a * matrix_b)
print("Shape: ", matrix_a.shape)
print("Dimensions: ", matrix_a.ndim)
print("Size: ", matrix_a.size)
print("DType: ", matrix_a.dtype)

tensor = np.array([[[1, 2], [3, 4]], [[5, 6], [7, 8]]])
print("Tensor:\n", tensor)

original_lists = np.arange(20)
print("Original array:\n", original_lists)

reshaped_array = original_lists.reshape(4, 5)
print("Reshaped array:\n", reshaped_array)

faltterned = reshaped_array.flatten()
print("Flattened array:\n", faltterned)

## Ravel is similar to flatten but returns a view instead of a copy
raveled = reshaped_array.ravel()
print("Raveled array:\n", raveled)

transposed = reshaped_array.T
print("Transposed array:\n", transposed)

arr_2d_unsorted = np.array([[9, 5, 4], [6, 1, 8], [3, 8, 2]])
print("Sorted array:\n", np.sort(arr_2d_unsorted, axis=0))  # Sort each column
print("Sorted array:\n", np.sort(arr_2d_unsorted, axis=1))  # Sort each row

numbers = np.arange(1, 11)
mask = numbers % 2 == 0
# mask = numbers > 5
even_numbers = numbers[mask]
print("Even numbers:", even_numbers)

indices = [0, 2, 4, 6, 8]
selected_numbers = numbers[indices]
print("Selected numbers:", selected_numbers)

where_result = np.where(numbers > 5)
print("Where result:", where_result)
print("Numbers greater than 5:", numbers[where_result])

conditional_array = np.where(numbers > 4, numbers *2, numbers)
print("Conditional array:", conditional_array)

condition_replace_array = np.where(numbers > 5, 0, numbers)
print("Condition replace array:", condition_replace_array)

numbers_one = np.array([1, 2, 3, 4, 5])
numbers_two = np.array([5, 4, 3, 2, 1])
concat_array = np.concatenate((numbers_one, numbers_two))
print("Concatenated array:", concat_array)

nums_one = np.array([1, 2, 3, 4, 5])
nums_two = np.array([5, 4, 3, 2, 1])
nums_three = np.array([10, 20, 30, 40, 50])

print("Comparison array:\n", np.array_equal(nums_one, nums_two))  # Check if arrays are equal
print("Comparison array:\n", np.array_equal(nums_one, nums_three))  # Check if arrays are equal
print("Comparison array:\n", np.array_equal(nums_two, nums_three))  # Check if arrays are equal

print("Compatibility array:\n", np.isclose(nums_one, nums_two))  # Check if arrays are close
print("Compatibility array:\n", np.isclose(nums_one, nums_three))  # Check if arrays are close
print("Compatibility array:\n", np.isclose(nums_two, nums_three))  # Check if arrays are close

print("Shape equality:\n", nums_one.shape == nums_two.shape)  # Check if shapes are equal   
print("Shape equality:\n", nums_one.shape == nums_three.shape)  # Check if shapes are equal
print("Shape compatibility:\n", nums_two.shape == nums_three.shape)  # Check if shapes are compatible

print("Stacked array:\n", np.stack((nums_one, nums_two, nums_three), axis=0))  # Stack along rows
print("Stacked array:\n", np.stack((nums_one, nums_two, nums_three), axis=1))  # Stack along columns

print("Horizontal stack:\n", np.hstack((nums_one, nums_two, nums_three)))  # Horizontal stack
print("Vertical stack:\n", np.vstack((nums_one, nums_two, nums_three)))

deleted_array = np.delete(nums_one, [1, 3])
print("Deleted array:\n", deleted_array)

# Data Structure: [restaurant_id, 2021, 2022, 2023, 2024]
sales_data = np.array([
    [1, 150000, 180000, 220000, 250000],  # Paradise Biryani
    [2, 120000, 140000, 160000, 190000],  # Beijing Bites
    [3, 200000, 230000, 260000, 300000],  # Pizza Hub
    [4, 180000, 210000, 240000, 270000],  # Burger Point
    [5, 160000, 185000, 205000, 230000]   # Chai Point
])

print("Sales data Shape:\n", sales_data.shape)
print("Print data exclude id:\n", sales_data[:, 1:])

print(np.sum(sales_data[:, 1:], axis=0))  # Total sales for each year
print(np.sum(sales_data[:, 1:], axis=1))  # Total sales for each restaurant
print(np.mean(sales_data[:, 1:], axis=0))  # Average sales for each year
print(np.mean(sales_data[:, 1:], axis=1))  # Average sales for
print(np.max(sales_data[:, 1:], axis=0))  # Maximum sales for each year
print(np.min(sales_data[:, 1:], axis=1))  # Minimum sales for each restaurant
print(np.cumsum(sales_data[:, 1:], axis=0))  # Cumulative sales for each year
print(np.cumsum(sales_data[:, 1:], axis=1))  # Cumulative sales for each restaurant

print(np.sort(sales_data[:, 1:], axis=0)[::-1][:3, :].cumsum(axis=0))  # Sort sales for each year
print(np.sort(sales_data[:, 1:], axis=1)[::-1][:3, :].cumsum(axis=1))  # Sort sales for each restaurant


restaurant_types = np.array(['Biryani', 'Chinese', 'Pizza', 'Burger', 'Tea'])

## Vectorize the string upper function to apply it to each element in the array
# vectorized_upper = np.vectorize(str.upper)
vectorized_func = np.vectorize(lambda x: x.upper())

print("Original restaurant types:\n", restaurant_types)
print("Uppercase restaurant types:\n", vectorized_func(restaurant_types))

## Brodcasting example: Adding a constant value to each element in the sales data (excluding restaurant_id)

monthly_average = sales_data[:, 1:] / 12  # Assuming 12 months in a year
monthly_average = np.round(monthly_average, 2)  # Round to 2 decimal places
print("Monthly average sales:\n", monthly_average)

for row in monthly_average:
    print([f"{value:.2f}" for value in row])  # Format each value to 2 decimal places

