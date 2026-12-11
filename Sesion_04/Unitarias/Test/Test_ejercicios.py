#import pytest
from Sesion_04.Unitarias.src.ejercicio import Calculadora

#@pytest.fixture
def calc():
    return Calculadora()

def test_sumar(calc):
    assert calc.sumar(3,5) == 8 