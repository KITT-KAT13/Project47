import math

angle = float(input("Enter an angle in degrees: "))

# Convert degrees to radians
radians = math.radians(angle)

sin_value = math.sin(radians)
cos_value = math.cos(radians)
tan_value = math.tan(radians)

print(f"sin({angle}) = {sin_value}")
print(f"cos({angle}) = {cos_value}")
print(f"tan({angle}) = {tan_value}")
