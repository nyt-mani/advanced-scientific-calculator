"""Application entry point."""
import tkinter as tk
from interface.main_window import CalculatorApp
def main():
    root=tk.Tk()
    CalculatorApp(root)
    root.mainloop()
if __name__ == "__main__": main()
