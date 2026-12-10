"""Descriptive statistics and probability."""
import statistics as stats
import math
def _data(values):
    values = list(values)
    if not values: raise ValueError("Provide at least one data value.")
    return values
def mean(v): return stats.mean(_data(v))
def median(v): return stats.median(_data(v))
def mode(v): return stats.multimode(_data(v))
def data_range(v): return max(_data(v))-min(v)
def variance(v, sample=True): return stats.variance(_data(v)) if sample else stats.pvariance(_data(v))
def standard_deviation(v, sample=True): return stats.stdev(_data(v)) if sample else stats.pstdev(_data(v))
def quartiles(v): return stats.quantiles(_data(v), n=4)
def combination(n,r): return math.comb(n,r)
def permutation(n,r): return math.perm(n,r)
def probability(favourable,total):
    if total <= 0 or not 0 <= favourable <= total: raise ValueError("Require 0 <= favourable <= total and total > 0.")
    return favourable/total
