"""Shared input parsing helpers."""
def parse_number_list(text):
    try: return [float(part.strip()) for part in text.replace(";", ",").split(",") if part.strip()]
    except ValueError as exc: raise ValueError("Enter comma-separated numeric values.") from exc
def parse_matrix(text):
    try: return [[float(x.strip()) for x in row.split(",")] for row in text.split(";") if row.strip()]
    except ValueError as exc: raise ValueError("Use rows separated by ; and columns by ,") from exc
