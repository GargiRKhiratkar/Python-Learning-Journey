# DIAMETER = 2 * R
# PERIMETER OF CIRCLE = 2 * 3.14 * RADIUS
# AREA OF CIRCLE = 3.14 * RADIUS ** 2
# AREA OF A 3D SPHERE = 4 * 3.14 * RADIUS ** 3
# VOLUME OF A 3D SPHERE = (4/3) * 3.14 * RADIUS ** 3

from math import pi
def circumference_of_circle(r):
    return round( 2 * pi * r, 4)
print(f"Circumference of circle is: {circumference_of_circle(56.9)}")


def Area_of_circle(r):
    return pi * r ** 2
print(f"fArea of circle is: {Area_of_circle(24.5)}")


def Area_of_3d_Sphere(r):
    return round(4 * pi * r ** 3, 4)
print(f"Area of a 3d sphere is: {Area_of_3d_Sphere(34.9)}")

from math import pi
def Voulme_of_3d_Sphere(r):
    return round((4/3) * pi * r ** 3, 4)
print(f"Volume of a 3d spehere is: {Voulme_of_3d_Sphere(12.78)}")