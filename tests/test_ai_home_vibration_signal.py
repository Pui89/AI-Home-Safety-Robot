"""Synthetic deterministic verification for AI HOME vibration filtering."""
import math
import unittest

from tools.ai_home_vibration_signal import (
    VibrationInputError, analyze_vibration_window, anti_alias_decimate,
    apply_fir, design_bandpass_fir, design_lowpass_fir,
    dominant_frequencies, time_domain_features,
)


class VibrationSignalPipelineTests(unittest.TestCase):
    def test_single_tone_peak_is_at_expected_frequency_bin(self):
        count, rate = 1024, 1024.0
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
        self.assertAlmostEqual(dominant_frequencies(signal, 256.0, top_n=1)[0]["frequency_hz"], 16.0, places=9)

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

    def test_invalid_clipping_flag_fails_closed(self):
        result = analyze_vibration_window([0.0] * 16, 100.0, clipped=1)
        self.assertEqual(result["status"], "INVALID_ACQUISITION_STATE")

    def test_valid_result_is_features_only_not_a_diagnosis(self):
        signal = [math.sin(2.0 * math.pi * 4.0 * i / 64.0) for i in range(64)]
        result = analyze_vibration_window(signal, 64.0, timestamp_s=12.5)
        self.assertEqual(result["status"], "VALID_FEATURES_ONLY")
        self.assertEqual(result["evidence_class"], "SOFTWARE_FEATURE_EXTRACTION_ONLY")
        self.assertEqual(result["diagnostic"], "NO_FAULT_DIAGNOSIS_OR_ANOMALY_DECISION")
        self.assertEqual(result["sample_count"], 64)

    def test_lowpass_preserves_passband_and_rejects_stopband(self):
        rate, count = 512.0, 4096
        signal = [math.sin(2 * math.pi * 10 * i / rate) + math.sin(2 * math.pi * 120 * i / rate) for i in range(count)]
        filtered = apply_fir(signal, design_lowpass_fir(rate, 30.0, taps=101))
        steady = filtered[256:]
        rms = math.sqrt(sum(v * v for v in steady) / len(steady))
        self.assertGreater(rms, 0.62)
        self.assertLess(rms, 0.80)

    def test_bandpass_rejects_low_and_high_out_of_band_components(self):
        rate, count = 512.0, 4096
        signal = [2 * math.sin(2 * math.pi * 2 * i / rate) + math.sin(2 * math.pi * 40 * i / rate) + 2 * math.sin(2 * math.pi * 100 * i / rate) for i in range(count)]
        coeffs = design_bandpass_fir(rate, 20.0, 60.0, taps=151)
        filtered = apply_fir(signal, coeffs)
        steady = filtered[512:]
        rms = math.sqrt(sum(v * v for v in steady) / len(steady))
        self.assertGreater(rms, 0.55)
        self.assertLess(rms, 0.85)

    def test_anti_alias_filter_reduces_energy_above_new_nyquist(self):
        rate, factor, count = 1024.0, 4, 4096
        signal = [math.sin(2 * math.pi * 40 * i / rate) + math.sin(2 * math.pi * 300 * i / rate) for i in range(count)]
        result = anti_alias_decimate(signal, rate, factor=factor, taps=127)
        output = result["samples"]
        steady = output[128:]
        rms = math.sqrt(sum(v * v for v in steady) / len(steady))
        self.assertGreater(rms, 0.55)
        self.assertLess(rms, 0.80)
        self.assertEqual(result["output_sample_rate_hz"], 256.0)
        self.assertEqual(result["evidence_class"], "SOFTWARE_SYNTHETIC_PIPELINE_ONLY")

    def test_fir_design_rejects_invalid_cutoffs_and_taps(self):
        for args in ((100.0, 50.0), (100.0, 0.0), (100.0, 10.0)):
            with self.subTest(args=args):
                taps = 64 if args[1] == 10.0 else 63
                with self.assertRaises(VibrationInputError):
                    design_lowpass_fir(*args, taps=taps)
        with self.assertRaises(VibrationInputError):
            design_bandpass_fir(100.0, 20.0, 10.0)

    def test_decimator_rejects_invalid_factor(self):
        with self.assertRaises(VibrationInputError):
            anti_alias_decimate([0.0] * 64, 256.0, factor=1)

    def test_large_but_representable_constant_samples_have_finite_features(self):
        features = time_domain_features([1e308, 1e308])
        self.assertEqual(features["mean"], 1e308)
        self.assertEqual(features["rms_ac"], 0.0)
        self.assertTrue(all(math.isfinite(value) for value in features.values()))

    def test_unrepresentable_variance_fails_closed(self):
        with self.assertRaises(VibrationInputError):
            time_domain_features([1e200, -1e200])

    def test_fft_rejects_nonfinite_intermediate_spectrum(self):
        with self.assertRaises(VibrationInputError):
            dominant_frequencies([1e308, -1e308] + [0.0] * 14, 100.0)

    def test_fir_rejects_nonfinite_output(self):
        with self.assertRaises(VibrationInputError):
            apply_fir([1e308, 1e308], [2.0, 0.0, 0.0])

    def test_bandpass_rejects_unrepresentable_sample_rate(self):
        with self.assertRaises(VibrationInputError):
            design_bandpass_fir(10 ** 400, 1.0, 2.0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
