import pytest
from src.convertisseur import (
    celsius_vers_fahrenheit,
    fahrenheit_vers_celsius,
    celsius_vers_kelvin,
    kelvin_vers_celsius
)

def test_0c_vers_fahrenheit():
    assert celsius_vers_fahrenheit(0) == 32

def test_100c_vers_fahrenheit():
    assert celsius_vers_fahrenheit(100) == 212

def test_273k_vers_celsius():
    assert kelvin_vers_celsius(273.15) == 0

def test_celsius_vers_kelvin_negatif():
    assert celsius_vers_kelvin(-273.15) == pytest.approx(0)

def test_kelvin_negatif_exception():
    with pytest.raises(ValueError):
        kelvin_vers_celsius(-1)

def test_valeur_decimale():
    assert celsius_vers_fahrenheit(36.6) == pytest.approx(97.88, rel=1e-3)