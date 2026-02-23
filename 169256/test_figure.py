from figure.triangle import total_surface_area as triangle_area, perimeter as triangle_perimeter
from figure.rectangle import total_surface_area as rectangle_area, perimeter as rectangle_perimeter

print("Triangle")
print(triangle_area(5, 5))
print(triangle_perimeter(5, 5, 5))

print(triangle_area(8, 7))
print(triangle_perimeter(2, 5, 4))

print("Rectangle")
print(rectangle_area(1, 2))
print(rectangle_perimeter(1, 2))

print(rectangle_area(4, 2))
print(rectangle_perimeter(4, 2))