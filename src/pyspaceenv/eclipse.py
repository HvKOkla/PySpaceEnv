
import numpy as np

from .constants import R_EARTH


def is_in_shadow(r_sat: np.ndarray, r_sun: np.ndarray) -> bool:
    r_sat = np.asarray(r_sat, dtype=float)
    r_sun = np.asarray(r_sun, dtype=float)

    sun_dir = r_sun / np.linalg.norm(r_sun)
    along = np.dot(r_sat, sun_dir)

    
    if along >= 0.0:
        return False

    
    perp = r_sat - along * sun_dir
    return bool(np.linalg.norm(perp) < R_EARTH)


def eclipse_fraction(r_sat: np.ndarray, r_sun: np.ndarray) -> float:
    return 0.0 if is_in_shadow(r_sat, r_sun) else 1.0