from math import pi


def total_surface_area(r, h):
    return 2 * pi * r * (r + h)


def volume(r, h):
    return pi * (r ** 2) * h
