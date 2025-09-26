"""Pruebas para el módulo de validadores."""

import unittest
from src.jhonny_antoni_quispe_mamani_pg2_tecba.validators import (
    ValidadorBase,
    ValidadorDatosPersonales,
    ValidadorDatosContacto
)


class TestValidadorBase(unittest.TestCase):
    """Pruebas para la clase ValidadorBase."""
    
    def test_validar_solo_numeros(self):
        """Prueba la validación de solo números."""
        self.assertTrue(ValidadorBase.validar_solo_numeros("12345"))
        self.assertFalse(ValidadorBase.validar_solo_numeros("123a5"))
        self.assertFalse(ValidadorBase.validar_solo_numeros(""))
        self.assertFalse(ValidadorBase.validar_solo_numeros("12 34"))
    
    def test_validar_solo_letras(self):
        """Prueba la validación de solo letras."""
        self.assertTrue(ValidadorBase.validar_solo_letras("Juan Pérez"))
        self.assertTrue(ValidadorBase.validar_solo_letras("María"))
        self.assertFalse(ValidadorBase.validar_solo_letras("Juan123"))
        self.assertFalse(ValidadorBase.validar_solo_letras(""))
    
    def test_validar_alfanumerico(self):
        """Prueba la validación alfanumérica."""
        self.assertTrue(ValidadorBase.validar_alfanumerico("Juan123"))
        self.assertTrue(ValidadorBase.validar_alfanumerico("ABC 123"))
        self.assertFalse(ValidadorBase.validar_alfanumerico("Juan@123"))
        self.assertFalse(ValidadorBase.validar_alfanumerico(""))


class TestValidadorDatosPersonales(unittest.TestCase):
    """Pruebas para la clase ValidadorDatosPersonales."""
    
    def setUp(self):
        self.validador = ValidadorDatosPersonales()
    
    def test_validar_edad(self):
        """Prueba la validación de edad."""
        self.assertTrue(self.validador.validar_edad(25))
        self.assertTrue(self.validador.validar_edad(0))
        self.assertTrue(self.validador.validar_edad(150))
        self.assertFalse(self.validador.validar_edad(-1))
        self.assertFalse(self.validador.validar_edad(151))
        self.assertFalse(self.validador.validar_edad("25"))
    
    def test_validar_nombre(self):
        """Prueba la validación de nombre."""
        self.assertTrue(self.validador.validar_nombre("Juan Pérez"))
        self.assertTrue(self.validador.validar_nombre("María"))
        self.assertFalse(self.validador.validar_nombre("A"))
        self.assertFalse(self.validador.validar_nombre("Juan123"))
        self.assertFalse(self.validador.validar_nombre(""))
    
    def test_validar_documento_identidad(self):
        """Prueba la validación de documento de identidad."""
        self.assertTrue(self.validador.validar_documento_identidad("12345678"))
        self.assertTrue(self.validador.validar_documento_identidad("1234567"))
        self.assertTrue(self.validador.validar_documento_identidad("1234567890"))
        self.assertFalse(self.validador.validar_documento_identidad("123456"))
        self.assertFalse(self.validador.validar_documento_identidad("12345678901"))
        self.assertFalse(self.validador.validar_documento_identidad("1234567a"))


class TestValidadorDatosContacto(unittest.TestCase):
    """Pruebas para la clase ValidadorDatosContacto."""
    
    def setUp(self):
        self.validador = ValidadorDatosContacto()
    
    def test_validar_email(self):
        """Prueba la validación de email."""
        self.assertTrue(self.validador.validar_email("test@example.com"))
        self.assertTrue(self.validador.validar_email("user.name@domain.co.uk"))
        self.assertFalse(self.validador.validar_email("invalid-email"))
        self.assertFalse(self.validador.validar_email("@example.com"))
        self.assertFalse(self.validador.validar_email("test@"))
        self.assertFalse(self.validador.validar_email(""))
    
    def test_validar_celular(self):
        """Prueba la validación de celular."""
        self.assertTrue(self.validador.validar_celular("1234567890"))
        self.assertTrue(self.validador.validar_celular("123456789012345"))
        self.assertTrue(self.validador.validar_celular("123 456 7890"))
        self.assertFalse(self.validador.validar_celular("123456789"))
        self.assertFalse(self.validador.validar_celular("1234567890123456"))
        self.assertFalse(self.validador.validar_celular("12345678a0"))
    
    def test_validar_direccion(self):
        """Prueba la validación de dirección."""
        self.assertTrue(self.validador.validar_direccion("Calle Falsa 123"))
        self.assertTrue(self.validador.validar_direccion("Av. Libertador 1234, CABA"))
        self.assertFalse(self.validador.validar_direccion("123"))
        self.assertFalse(self.validador.validar_direccion(""))


if __name__ == '__main__':
    unittest.main()