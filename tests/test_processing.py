from algorithms.signal_processing import gauge_stats


def test_gauge_stats():
gauges = [1670, 1671, 1670, 1672]
s = gauge_stats(gauges)
assert round(s['mean'], 3) == 1670.75
assert s['min'] == 1670
assert s['max'] == 1672
