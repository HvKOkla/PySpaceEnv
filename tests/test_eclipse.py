import numpy as np

from pyspaceenv.constants import R_EARTH
from pyspaceenv.eclipse import eclipse_fraction, is_in_shadow


def test_sunlit_side():
    r_sun = np.array([1.0, 0.0, 0.0]) * 1.5e11  
    r_sat = np.array([R_EARTH + 400e3, 0.0, 0.0])  
    assert not is_in_shadow(r_sat, r_sun)
    assert eclipse_fraction(r_sat, r_sun) == 1.0


def test_shadow_center():
    r_sun = np.array([1.0, 0.0, 0.0]) * 1.5e11
    r_sat = np.array([-(R_EARTH + 400e3), 0.0, 0.0])  
    assert is_in_shadow(r_sat, r_sun)
    assert eclipse_fraction(r_sat, r_sun) == 0.0


def test_shadow_edge():
    r_sun = np.array([1.0, 0.0, 0.0]) * 1.5e11
    r_sat = np.array([-7e6, R_EARTH + 1e5, 0.0])
    assert not is_in_shadow(r_sat, r_sun)


def test_shadow_edge_inside():
    r_sun = np.array([1.0, 0.0, 0.0]) * 1.5e11
    r_sat = np.array([-7e6, R_EARTH - 1e5, 0.0])
    assert is_in_shadow(r_sat, r_sun)