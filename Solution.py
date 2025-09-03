import numpy as np

class DataAcquisition:
    def __init__(self, sampling_interval_cm=25, max_speed_kmh=200):
        self.sampling_interval = sampling_interval_cm / 100  # meters
        self.max_speed = max_speed_kmh / 3.6  # m/s
        self.time_step = self.sampling_interval / self.max_speed  # seconds per sample

    def simulate_track_geometry(self, length_m=1000):
        """
        Simulate track geometry parameters over a given length.
        Returns dict of numpy arrays for gauge, alignment, unevenness, twist, cross_level, curve.
        """
        samples = int(length_m / self.sampling_interval)
        x = np.linspace(0, length_m, samples)

        # Simulate parameters with noise
        gauge = 1435 + 5 * np.sin(2 * np.pi * x / 100) + np.random.normal(0, 0.5, samples)  # mm
        alignment = 0.5 * np.sin(2 * np.pi * x / 200) + np.random.normal(0, 0.1, samples)  # mm
        unevenness = 1.0 * np.sin(2 * np.pi * x / 50) + np.random.normal(0, 0.2, samples)  # mm
        twist = 0.2 * np.sin(2 * np.pi * x / 150) + np.random.normal(0, 0.05, samples)  # mm/m
        cross_level = 2.0 * np.sin(2 * np.pi * x / 300) + np.random.normal(0, 0.3, samples)  # mm
        curve = 0.01 * np.sin(2 * np.pi * x / 400) + np.random.normal(0, 0.001, samples)  # 1/m

        return {
            'chainage_m': x,
            'gauge_mm': gauge,
            'alignment_mm': alignment,
            'unevenness_mm': unevenness,
            'twist_mm_per_m': twist,
            'cross_level_mm': cross_level,
            'curve_1_per_m': curve
        }

    def simulate_acceleration(self, length_m=1000):
        """
        Simulate vertical and lateral acceleration data.
        """
        samples = int(length_m / self.sampling_interval)
        x = np.linspace(0, length_m, samples)

        vertical_acc = 0.5 * np.sin(2 * np.pi * x / 20) + np.random.normal(0, 0.1, samples)  # m/s^2
        lateral_acc = 0.3 * np.sin(2 * np.pi * x / 30) + np.random.normal(0, 0.05, samples)  # m/s^2

        return {
            'chainage_m': x,
            'vertical_acc_m_s2': vertical_acc,
            'lateral_acc_m_s2': lateral_acc
        }
