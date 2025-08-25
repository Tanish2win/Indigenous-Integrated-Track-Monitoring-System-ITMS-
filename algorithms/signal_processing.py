import numpy as np


def lowpass_filter(x, alpha=0.1):
"""Simple exponential low-pass filter"""
y = np.zeros_like(x)
y[0] = x[0]
for i in range(1, len(x)):
y[i] = alpha * x[i] + (1-alpha) * y[i-1]
return y


# Example: compute simple gauge stats
def gauge_stats(gauges):
arr = np.array(gauges, dtype=float)
return {
'min': float(np.min(arr)),
'max': float(np.max(arr)),
'mean': float(np.mean(arr)),
'std': float(np.std(arr))
}
