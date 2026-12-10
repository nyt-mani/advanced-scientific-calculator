"""Trigonometric and angle conversion utilities."""
import math
def _angle(x, mode): return math.radians(x) if mode.upper() == "DEG" else x
def _out(x, mode): return math.degrees(x) if mode.upper() == "DEG" else x
def sin(x, mode="DEG"): return math.sin(_angle(x, mode))
def cos(x, mode="DEG"): return math.cos(_angle(x, mode))
def tan(x, mode="DEG"): return math.tan(_angle(x, mode))
def asin(x, mode="DEG"): return _out(math.asin(x), mode)
def acos(x, mode="DEG"): return _out(math.acos(x), mode)
def atan(x, mode="DEG"): return _out(math.atan(x), mode)
