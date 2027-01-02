"""Dependency-free vibration signal processing for AI HOME simulation.

Implements windowed-sinc FIR low-pass/band-pass filtering and anti-alias
filtering before integer decimation. This is a software reference pipeline,
not an analogue front-end, sensor calibration, diagnosis, or safety function.
Synthetic tests establish algorithm behaviour only.
"""
from __future__ import annotations

import math
from typing import Iterable, Sequence


class VibrationInputError(ValueError):
    """Raised when a vibration window or its acquisition metadata is invalid."""


def _finite_number(value: object) -> bool:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return False
    try:
        return math.isfinite(float(value))
    except (OverflowError, TypeError, ValueError):
        return False


def _stable_mean(values: tuple[float, ...]) -> float:
    """Compute a mean without overflowing an otherwise representable average."""
    scale = max(abs(value) for value in values)
    if scale == 0.0:
        return 0.0
    try:
        result = scale * (math.fsum(value / scale for value in values) / len(values))
    except (OverflowError, ValueError) as exc:
        raise VibrationInputError("sample mean is outside the supported numeric range") from exc
    if not math.isfinite(result):
        raise VibrationInputError("sample mean is outside the supported numeric range")
    return result


def _validated_window(
    samples: Iterable[float],
    sample_rate_hz: float,
    *,
    minimum_samples: int = 8,
) -> tuple[tuple[float, ...], float]:
    if not _finite_number(sample_rate_hz) or float(sample_rate_hz) <= 0:
        raise VibrationInputError("sample_rate_hz must be a finite positive number")
    try:
        raw_values = tuple(samples)
        if any(not _finite_number(value) for value in raw_values):
            raise VibrationInputError("samples must be finite numeric measurements, not booleans")
        values = tuple(float(value) for value in raw_values)
    except TypeError as exc:
        raise VibrationInputError("samples must be a finite numeric sequence") from exc
    if len(values) < minimum_samples:
        raise VibrationInputError(f"at least {minimum_samples} samples are required")
    if len(values) & (len(values) - 1):
        raise VibrationInputError("window length must be a power of two")
    return values, float(sample_rate_hz)


def time_domain_features(samples: Iterable[float]) -> dict[str, float]:
    """Return descriptive time-domain features for a finite sample window."""
    try:
        raw_values = tuple(samples)
        if any(not _finite_number(value) for value in raw_values):
            raise VibrationInputError("samples must be finite numeric measurements, not booleans")
        values = tuple(float(value) for value in raw_values)
    except TypeError as exc:
        raise VibrationInputError("samples must be a finite numeric sequence") from exc
    if len(values) < 2:
        raise VibrationInputError("at least two finite samples are required")
    mean = _stable_mean(values)
    centered = tuple(value - mean for value in values)
    scale = max(abs(value) for value in centered)
    if scale == 0.0:
        mean_square = rms = peak = kurtosis = 0.0
    else:
        normalized = tuple(value / scale for value in centered)
        try:
            normalized_mean_square = math.fsum(value * value for value in normalized) / len(normalized)
            mean_square = (scale * scale) * normalized_mean_square
            rms = scale * math.sqrt(normalized_mean_square)
            peak = scale * max(abs(value) for value in normalized)
            kurtosis = (
                math.fsum(value ** 4 for value in normalized) / len(normalized)
                / (normalized_mean_square ** 2)
            )
        except (OverflowError, ValueError) as exc:
            raise VibrationInputError("time-domain feature calculation exceeded numeric range") from exc
        if not all(math.isfinite(value) for value in (mean_square, rms, peak, kurtosis)):
            raise VibrationInputError("time-domain feature calculation exceeded numeric range")
    crest_factor = peak / rms if rms > 0 else 0.0
    if not all(math.isfinite(value) for value in (mean, crest_factor)):
        raise VibrationInputError("time-domain feature calculation exceeded numeric range")
    return {
        "mean": mean,
        "rms_ac": rms,
        "peak_abs_ac": peak,
        "crest_factor": crest_factor,
        "variance": mean_square,
        "kurtosis": kurtosis,
    }


def _fft(values: tuple[complex, ...]) -> tuple[complex, ...]:
    """Iterative radix-2 Cooley-Tukey FFT."""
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
    """Return strongest non-DC Hann-windowed bins; amplitudes are relative."""
    values, rate = _validated_window(samples, sample_rate_hz)
    if isinstance(top_n, bool) or not isinstance(top_n, int) or top_n < 1:
        raise VibrationInputError("top_n must be a positive integer")
    mean = _stable_mean(values)
    n = len(values)
    windowed = tuple(
        complex((value - mean) * (0.5 - 0.5 * math.cos(2.0 * math.pi * index / (n - 1))), 0.0)
        for index, value in enumerate(values)
    )
    if any(not math.isfinite(value.real) or not math.isfinite(value.imag) for value in windowed):
        raise VibrationInputError("windowed samples exceeded numeric range")
    spectrum = _fft(windowed)
    if any(not math.isfinite(value.real) or not math.isfinite(value.imag) for value in spectrum):
        raise VibrationInputError("FFT spectrum exceeded numeric range")
    bins = [
        {"frequency_hz": index * rate / n, "relative_amplitude": abs(spectrum[index])}
        for index in range(1, n // 2 + 1)
    ]
    bins.sort(key=lambda item: item["relative_amplitude"], reverse=True)
    return bins[: min(top_n, len(bins))]


def _sinc(value: float) -> float:
    return 1.0 if abs(value) < 1e-14 else math.sin(math.pi * value) / (math.pi * value)


def design_lowpass_fir(sample_rate_hz: float, cutoff_hz: float, *, taps: int = 63) -> tuple[float, ...]:
    """Design an odd-length Blackman-windowed low-pass FIR; no hardware claim."""
    if not _finite_number(sample_rate_hz) or not _finite_number(cutoff_hz):
        raise VibrationInputError("sample rate and cutoff must be finite numbers")
    rate, cutoff = float(sample_rate_hz), float(cutoff_hz)
    if rate <= 0 or cutoff <= 0 or cutoff >= rate / 2:
        raise VibrationInputError("require 0 < cutoff_hz < Nyquist")
    if isinstance(taps, bool) or not isinstance(taps, int) or taps < 7 or taps % 2 == 0:
        raise VibrationInputError("FIR taps must be an odd integer >= 7")
    middle = (taps - 1) / 2
    normalized_cutoff = cutoff / rate
    coefficients = []
    for index in range(taps):
        offset = index - middle
        ideal = 2.0 * normalized_cutoff * _sinc(2.0 * normalized_cutoff * offset)
        window = 0.42 - 0.5 * math.cos(2.0 * math.pi * index / (taps - 1)) + 0.08 * math.cos(4.0 * math.pi * index / (taps - 1))
        coefficients.append(ideal * window)
    total = math.fsum(coefficients)
    if not math.isfinite(total) or abs(total) < 1e-15:
        raise VibrationInputError("FIR design normalization failed")
    return tuple(value / total for value in coefficients)


def design_bandpass_fir(
    sample_rate_hz: float,
    low_cut_hz: float,
    high_cut_hz: float,
    *,
    taps: int = 63,
) -> tuple[float, ...]:
    """Design a band-pass FIR as the difference of two low-pass designs."""
    if not _finite_number(low_cut_hz) or not _finite_number(high_cut_hz):
        raise VibrationInputError("band edges must be finite numbers")
    low, high = float(low_cut_hz), float(high_cut_hz)
    if not _finite_number(sample_rate_hz):
        raise VibrationInputError("sample rate must be finite")
    rate = float(sample_rate_hz)
    if rate <= 0 or low <= 0 or high <= low or high >= rate / 2:
        raise VibrationInputError("require 0 < low_cut_hz < high_cut_hz < Nyquist")
    upper = design_lowpass_fir(rate, high, taps=taps)
    lower = design_lowpass_fir(rate, low, taps=taps)
    coefficients = tuple(a - b for a, b in zip(upper, lower))
    if any(not math.isfinite(value) for value in coefficients):
        raise VibrationInputError("band-pass FIR coefficients exceeded numeric range")
    return coefficients


def apply_fir(samples: Iterable[float], coefficients: Sequence[float]) -> tuple[float, ...]:
    """Apply causal FIR with zero initial history; output length equals input."""
    try:
        raw = tuple(samples)
        coeffs = tuple(coefficients)
    except TypeError as exc:
        raise VibrationInputError("samples and coefficients must be finite sequences") from exc
    if not raw or any(not _finite_number(v) for v in raw):
        raise VibrationInputError("samples must be a non-empty finite numeric sequence")
    if len(coeffs) < 3 or len(coeffs) % 2 == 0 or any(not _finite_number(v) for v in coeffs):
        raise VibrationInputError("FIR coefficients must be finite, odd-length and contain >= 3 taps")
    values = tuple(float(v) for v in raw)
    taps = tuple(float(v) for v in coeffs)
    output = []
    try:
        for index in range(len(values)):
            value = math.fsum(taps[k] * values[index - k] for k in range(min(index + 1, len(taps))))
            if not math.isfinite(value):
                raise VibrationInputError("FIR output exceeded numeric range")
            output.append(value)
    except (OverflowError, ValueError) as exc:
        raise VibrationInputError("FIR output exceeded numeric range") from exc
    return tuple(output)


def anti_alias_decimate(
    samples: Iterable[float],
    sample_rate_hz: float,
    *,
    factor: int,
    taps: int = 63,
) -> dict[str, object]:
    """Low-pass before integer decimation; reports startup transient explicitly."""
    values, rate = _validated_window(samples, sample_rate_hz)
    if isinstance(factor, bool) or not isinstance(factor, int) or factor < 2:
        raise VibrationInputError("decimation factor must be an integer >= 2")
    output_rate = rate / factor
    cutoff = 0.8 * (output_rate / 2.0)
    coeffs = design_lowpass_fir(rate, cutoff, taps=taps)
    filtered = apply_fir(values, coeffs)
    return {
        "samples": filtered[::factor],
        "input_sample_rate_hz": rate,
        "output_sample_rate_hz": output_rate,
        "decimation_factor": factor,
        "anti_alias_cutoff_hz": cutoff,
        "fir_taps": taps,
        "startup_transient_samples": taps - 1,
        "evidence_class": "SOFTWARE_SYNTHETIC_PIPELINE_ONLY",
    }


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
    if not isinstance(clipped, bool):
        return {"status": "INVALID_ACQUISITION_STATE", "reason": "clipping_flag_invalid"}
    if clipped:
        return {"status": "CLIPPED", "reason": "acquisition_clipping_detected"}
    if timestamp_s is not None and (
        not _finite_number(timestamp_s)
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
