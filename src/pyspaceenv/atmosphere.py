
import numpy as np

from .constants import G0, R_AIR

_LAYERS = [
    (0.0,     288.15, -0.0065, 101325.0),
    (11000.0, 216.65,  0.0,     22632.06),
    (20000.0, 216.65,  0.001,    5474.889),
    (32000.0, 228.65,  0.0028,    868.0187),
    (47000.0, 270.65,  0.0,       110.9063),
    (51000.0, 270.65, -0.0028,     66.93887),
    (71000.0, 214.65, -0.002,       3.956420),
]


def _layer(h: float):
    h = float(h)
    for i, layer in enumerate(_LAYERS):
        h0 = layer[0]
        h_next = _LAYERS[i + 1][0] if i + 1 < len(_LAYERS) else 86000.0
        if h0 <= h < h_next:
            return layer
    raise ValueError(f"Altitude {h} m outside 0–86 km")


def temperature(h: float) -> float:
    h0, T0, L, _ = _layer(h)
    return T0 + L * (float(h) - h0)


def pressure(h: float) -> float:
    h0, T0, L, p0 = _layer(h)
    h = float(h)
    if L == 0.0:
        return p0 * np.exp(-G0 * (h - h0) / (R_AIR * T0))
    T = T0 + L * (h - h0)
    return p0 * (T / T0) ** (-G0 / (R_AIR * L))


def density(h: float) -> float:
    return pressure(h) / (R_AIR * temperature(h))