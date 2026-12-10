"""Matplotlib function plotting."""
import numpy as np
import sympy as sp
import matplotlib.pyplot as plt
class Plotter:
    def __init__(self, angle_mode="DEG"): self.angle_mode = angle_mode
    def plot(self, expressions, x_min=-10, x_max=10, points=500, grid=True):
        x = sp.Symbol("x")
        values = np.linspace(float(x_min), float(x_max), int(points))
        fig, ax = plt.subplots(figsize=(8,5))
        for expression in expressions:
            expr = sp.sympify(expression)
            if self.angle_mode == "DEG":
                expr = expr.xreplace({}) 
                expr = expr.subs(sp.sin(x), sp.sin(sp.pi*x/180)).subs(sp.cos(x), sp.cos(sp.pi*x/180)).subs(sp.tan(x), sp.tan(sp.pi*x/180))
            fn = sp.lambdify(x, expr, modules=["numpy"])
            with np.errstate(all="ignore"):
                y = fn(values)
            ax.plot(values, y, label=f"y = {expression}")
        ax.axhline(0, linewidth=.8); ax.axvline(0, linewidth=.8)
        ax.grid(bool(grid), alpha=.3); ax.legend(); ax.set_xlabel("x"); ax.set_ylabel("y")
        fig.tight_layout()
        return fig
