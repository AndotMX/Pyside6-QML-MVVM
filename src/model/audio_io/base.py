from dataclasses import dataclass

import numpy as np

type ArrayD1 = np.ndarray[tuple[int], np.dtype[np.float64]]
type ArrayD2 = np.ndarray[tuple[int, int], np.dtype[np.float64]]


@dataclass(order=True)
class Waveform:
    """Basic waveform data that the audio generator will create"""

    wave_type: str
    amplitude: float
    frequency: float
    phase: int = 0
    file: str | None = None


# Create audio generator based on diferent waveforms using dependency injection


def _time_scape(t1: float, t0: float = 0.0, sr=48000) -> ArrayD1:
    num_points = round(sr * (t1 - t0))
    return np.linspace(t0, t1, num_points, endpoint=True)


def sine(amp: float, freq: float, t: float = 1.0, phase: int = 0, sr=48000) -> ArrayD1:
    _t = _time_scape(t, sr=sr)
    return amp * np.sin(_t * 2 * np.pi * freq + phase)


breakpoint()
