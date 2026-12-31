"""Dependency-free vibration window analysis for AI HOME.

This module provides deterministic signal features only. It does not select a
sensor, calibrate hardware, diagnose a fault, or decide whether vibration is safe.
No anomaly threshold is defined until physical reference data is available.
"""
from __future__ import annotations

import math
from typing import Iterable


class VibrationInputError(ValueError):
    """Raised when a vibration window or its acquisition metadata is invalid."""


def _validated_window(
    samples: Iterable[float],
    sample_rate_hz: float,
    *,
    minimum_samples: int = 8,
) -> tuple[tuple[float, ...], float]:
    if isinstance(sample_rate_hz, bool):
        raise VibrationInputError("sample_rate_hz must be a finite positive number")
    try:
        rate = float(sample_rate_hz)
    except (TypeError, ValueError) as exc:
        raise VibrationInputError("sample_rate_hz must be a finite positive number") from exc
    if not math.isfinite(rate) or rate <= 0:
        raise VibrationInputError("sample_rate_hz must be a finite positive number")

    try:
        raw_values = tuple(samples)
        if any(isinstance(value, bool) for value in raw_values):
            raise VibrationInputError("samples must be finite numeric measurements, not booleans")
        values = tuple(float(value) for value in raw_values)
    except (TypeError, ValueError) as exc:
        if isinstance(exc, VibrationInputError):
            raise
        raise VibrationInputError("samples must be a finite numeric sequence") from exc
    if len(values) < minimum_samples:
        raise VibrationInputError(f"at least {minimum_samples} samples are required")
    if any(not math.isfinite(value) for value in values):
        raise VibrationInputError("samples must not contain NaN or infinity")
    if len(values) & (len(values) - 1):
        raise VibrationInputError("window length must be a power of two")
    return values, rate


def time_domain_features(samples: Iterable[float]) -> dict[str, float]:
    """Return descriptive time-domain features for a finite sample window."""
    try:
        raw_values = tuple(samples)
        if any(isinstance(value, bool) for value in raw_values):
            raise VibrationInputError("samples must be finite numeric measurements, not booleans")
        values = tuple(float(value) for value in raw_values)
    except (TypeError, ValueError) as exc:
        if isinstance(exc, VibrationInputError):
            raise
        raise VibrationInputError("samples must be a finite numeric sequence") from exc
    if len(values) < 2 or any(not math.isfinite(value) for value in values):
        raise VibrationInputError("at least two finite samples are required")

    mean = math.fsum(values) / len(values)
    centered = tuple(value - mean for value in values)
    mean_square = math.fsum(value * value for value in centered) / len(centered)
    rms = math.sqrt(mean_square)
    peak = max(abs(value) for value in centered)
    variance = mean_square
    kurtosis = (
        math.fsum(value ** 4 for value in centered) / len(centered) / (variance ** 2)
        if variance > 0 else 0.0
    )
    return {
        "mean": mean,
        "rms_ac": rms,
        "peak_abs_ac": peak,
        "crest_factor": peak / rms if rms > 0 else 0.0,
        "variance": variance,
        "kurtosis": kurtosis,
    }


def _fft(values: tuple[complex, ...]) -> tuple[complex, ...]:
    """Iterative radix-2 Cooley-Tukey FFT; input length must be a power of two."""
    n = len(values)
    if n < 2 or n & (n - 1):
        raise VibrationInputError("FFT input length must be a power of two")

    output = list(values)
    j = 0
    for i in range(1, n):
        bit = n >> 1
        while j & bit:
            j ^= bit
            bit >>= 1
        j ^= bit
        if i < j:
            output[i], output[j] = output[j], output[i]

    size = 2
    while size <= n:
        half = size // 2
        angle = -2.0 * math.pi / size
        root = complex(math.cos(angle), math.sin(angle))
        for start in range(0, n, size):
            factor = 1.0 + 0.0j
            for offset in range(half):
                even = output[start + offset]
                odd = factor * output[start + offset + half]
                output[start + offset] = even + odd
                output[start + offset + half] = even - odd
                factor *= root
        size *= 2
    return tuple(output)


def dominant_frequencies(
    samples: Iterable[float],
    sample_rate_hz: float,
    *,
    top_n: int = 5,
) -> list[dict[str, float]]:
    """Return strongest non-DC single-sided Hann-windowed spectral bins.

    Amplitudes are relative window-spectrum amplitudes, not calibrated
    acceleration amplitudes. Use calibrated acquisition and an appropriate
    amplitude correction before comparing physical measurements.
    """
    values, rate = _validated_window(samples, sample_rate_hz)
    if isinstance(top_n, bool) or not isinstance(top_n, int) or top_n < 1:
        raise VibrationInputError("top_n must be a positive integer")

    mean = math.fsum(values) / len(values)
    n = len(values)
    windowed = tuple(
        complex((value - mean) * (0.5 - 0.5 * math.cos(2.0 * math.pi * index / (n - 1))), 0.0)
        for index, value in enumerate(values)
    )
    spectrum = _fft(windowed)
    bins = [
        {"frequency_hz": index * rate / n, "relative_amplitude": abs(spectrum[index])}
        for index in range(1, n // 2 + 1)
    ]
    bins.sort(key=lambda item: item["relative_amplitude"], reverse=True)
    return bins[: min(top_n, len(bins))]


def analyze_vibration_window(
    samples: Iterable[float],
    sample_rate_hz: float,
    *,
    sensor_status: str = "OK",
    clipped: bool = False,
    timestamp_s: float | None = None,
) -> dict[str, object]:
    """Analyze one window and fail closed on acquisition-health faults."""
    if sensor_status != "OK":
        return {"status": "SENSOR_FAULT", "reason": "sensor_status_not_ok"}
    if clipped:
        return {"status": "CLIPPED", "reason": "acquisition_clipping_detected"}
    if timestamp_s is not None and (
        isinstance(timestamp_s, bool)
        or not isinstance(timestamp_s, (int, float))
        or not math.isfinite(float(timestamp_s))
    ):
        return {"status": "INVALID_TIMESTAMP", "reason": "timestamp_not_finite"}

    values, rate = _validated_window(samples, sample_rate_hz)
    return {
        "status": "VALID_FEATURES_ONLY",
        "sample_count": len(values),
        "sample_rate_hz": rate,
        "frequency_resolution_hz": rate / len(values),
        "timestamp_s": float(timestamp_s) if timestamp_s is not None else None,
        "time_features": time_domain_features(values),
        "dominant_frequencies": dominant_frequencies(values, rate),
        "diagnostic": "NO_FAULT_DIAGNOSIS_OR_ANOMALY_DECISION",
        "evidence_class": "SOFTWARE_FEATURE_EXTRACTION_ONLY",
    }
