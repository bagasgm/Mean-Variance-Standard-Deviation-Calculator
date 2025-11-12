# test_manual.py
from mean_var_std import calculate

# Test with the example input
result = calculate([0,1,2,3,4,5,6,7,8])
print("Result for [0,1,2,3,4,5,6,7,8]:")
for key, value in result.items():
    print(f"{key}: {value}")
print()

# Test with different input
result2 = calculate([1,2,3,4,5,6,7,8,9])
print("Result for [1,2,3,4,5,6,7,8,9]:")
for key, value in result2.items():
    print(f"{key}: {value}")
print()

# Test error case
try:
    calculate([1,2,3])  # Should raise ValueError
except ValueError as e:
    print(f"Error correctly caught: {e}")