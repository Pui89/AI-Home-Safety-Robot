"""Synthetic-only tests for the dependency-free AI HOME vibration feature pipeline."""
import math
import unittest

from tools.ai_home_vibration_signal import (
    VibrationInputError,
    analyze_vibration_window,
    dominant_frequencies,
    time_domain_features,
)


class VibrationSignalPipelineTests(unittest.TestCase):
    def test_single_tone_peak_is_at_expected_frequency_bin(self):
        count = 1024
        rate = 1024.0
        signal = [2.0 * math.sin(2.0 * math.pi * 64.0 * i / rate) for i in range(count)]
        peak = dominant_frequencies(signal, rate, top_n=1)[0]
        self.assertAlmostEqual(peak["frequency_hz"], 64.0, places=9)
        self.assertGreater(peak["relative_amplitude"], 100.0)

    def test_dc_offset_is_removed_from_ac_rms_and_spectrum(self):
        count = 256
        signal = [100.0 + math.sin(2.0 * math.pi * 16.0 * i / count) for i in range(count)]
        features = time_domain_features(signal)
        self.assertAlmostEqual(features["mean"], 100.0, places=9)
        self.assertAlmostEqual(features["rms_ac"], math.sqrt(0.5), places=3)
        peak = dominant_frequencies(signal, 256.0, top_n=1)[0]
        self.assertAlmostEqual(peak["frequency_hz"], 16.0, places=9)

    def test_impulse_has_high_crest_factor_and_kurtosis(self):
        signal = [0.0] * 64
        signal[32] = 10.0
        features = time_domain_features(signal)
        self.assertGreater(features["crest_factor"], 7.0)
        self.assertGreater(features["kurtosis"], 50.0)

    def test_rejects_non_power_of_two_window(self):
        with self.assertRaises(VibrationInputError):
            dominant_frequencies([0.0] * 15, 100.0)

    def test_rejects_non_finite_samples(self):
        with self.assertRaises(VibrationInputError):
            dominant_frequencies([0.0] * 7 + [float("nan")], 100.0)

    def test_rejects_invalid_sample_rate(self):
        for rate in (0.0, float("inf"), True):
            with self.subTest(rate=rate):
                with self.assertRaises(VibrationInputError):
                    dominant_frequencies([0.0] * 16, rate)

    def test_rejects_boolean_measurement_samples(self):
        with self.assertRaises(VibrationInputError):
            dominant_frequencies([0.0] * 15 + [True], 100.0)
        with self.assertRaises(VibrationInputError):
            time_domain_features([0.0, True])

    def test_sensor_fault_fails_closed_without_features(self):
        result = analyze_vibration_window([0.0] * 16, 100.0, sensor_status="DISCONNECTED")
        self.assertEqual(result["status"], "SENSOR_FAULT")
        self.assertNotIn("time_features", result)

    def test_clipping_fails_closed_without_features(self):
        result = analyze_vibration_window([0.0] * 16, 100.0, clipped=True)
        self.assertEqual(result["status"], "CLIPPED")
        self.assertNotIn("dominant_frequencies", result)

    def test_invalid_timestamp_is_rejected(self):
        result = analyze_vibration_window([0.0] * 16, 100.0, timestamp_s=float("nan"))
        self.assertEqual(result["status"], "INVALID_TIMESTAMP")

    def test_valid_result_is_features_only_not_a_diagnosis(self):
        signal = [math.sin(2.0 * math.pi * 4.0 * i / 64.0) for i in range(64)]
        result = analyze_vibration_window(signal, 64.0, timestamp_s=12.5)
        self.assertEqual(result["status"], "VALID_FEATURES_ONLY")
        self.assertEqual(result["evidence_class"], "SOFTWARE_FEATURE_EXTRACTION_ONLY")
        self.assertEqual(result["diagnostic"], "NO_FAULT_DIAGNOSIS_OR_ANOMALY_DECISION")
        self.assertEqual(result["sample_count"], 64)

    def test_rejects_invalid_top_n(self):
        with self.assertRaises(VibrationInputError):
            dominant_frequencies([0.0] * 16, 100.0, top_n=0)
        with self.assertRaises(VibrationInputError):
            dominant_frequencies([0.0] * 16, 100.0, top_n=True)


if __name__ == "__main__":
    unittest.main(verbosity=2)
