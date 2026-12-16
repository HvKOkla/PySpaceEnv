import numpy as np
import pytest

from pyspaceenv.atmosphere import density, pressure, temperature


def test_sea_level():
    assert np.isclose(temperature(0.0), 288.15, atol=1e-6)
    assert np.isclose(pressure(0.0), 101325.0, atol=1e-3)
    assert np.isclose(density(0.0), 1.225, atol=1e-3)


def test_tropopause():
    assert np.isclose(temperature(11000.0), 216.65, atol=1e-6)
    assert np.isclose(pressure(11000.0), 22632.06, atol=1.0)


def test_stratosphere():
    assert np.isclose(temperature(20000.0), 216.65, atol=1e-6)
    assert np.isclose(pressure(20000.0), 5474.889, atol=0.1)


def test_out_of_range():
    with pytest.raises(ValueError):
        temperature(100000.0)