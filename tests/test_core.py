"""Pruebas para el módulo core."""

import unittest
from src.jhonny_antoni_quispe_mamani_pg2_tecba.core import Persona


class TestPersona(unittest.TestCase):
    """Pruebas para la clase Persona."""
    
    def test_construccion_basica(self):
        """Prueba la construcción básica de una persona."""
        persona = (Persona()
                   .set_nombre("Juan Pérez")
                   .set_edad(30)
                   .build())
        
        self.assertEqual(persona.nombre, "Juan Pérez")
        self.assertEqual(persona.edad, 30)
    
    def test_construccion_completa(self):
        """Prueba la construcción completa de una persona."""
        persona = (Persona()
                   .set_nombre("María García")
                   .set_edad(25)
                   .set_documento("12345678")
                   .set_email("maria@example.com")
                   .set_celular("1234567890")
                   .set_direccion("Calle Falsa 123")
                   .build())
        
        self.assertEqual(persona.nombre, "María García")
        self.assertEqual(persona.edad, 25)
        self.assertEqual(persona.documento, "12345678")
        self.assertEqual(persona.email, "maria@example.com")
        self.assertEqual(persona.celular, "1234567890")
        self.assertEqual(persona.direccion, "Calle Falsa 123")
    
    def test_validacion_nombre_invalido(self):
        """Prueba que se lance error con nombre inválido."""
        with self.assertRaises(ValueError):
            Persona().set_nombre("123")
        
        with self.assertRaises(ValueError):
            Persona().set_nombre("A")
    
    def test_validacion_edad_invalida(self):
        """Prueba que se lance error con edad inválida."""
        with self.assertRaises(ValueError):
            Persona().set_edad(-1)
        
        with self.assertRaises(ValueError):
            Persona().set_edad(151)
    
    def test_validacion_email_invalido(self):
        """Prueba que se lance error con email inválido."""
        with self.assertRaises(ValueError):
            Persona().set_email("email-invalido")
    
    def test_build_sin_nombre(self):
        """Prueba que se lance error al construir sin nombre."""
        with self.assertRaises(ValueError):
            Persona().set_edad(25).build()
    
    def test_to_dict(self):
        """Prueba la conversión a diccionario."""
        persona = (Persona()
                   .set_nombre("Carlos López")
                   .set_edad(35)
                   .set_email("carlos@example.com")
                   .build())
        
        esperado = {
            "nombre": "Carlos López",
            "edad": 35,
            "documento": None,
            "email": "carlos@example.com",
            "celular": None,
            "direccion": None
        }
        
        self.assertEqual(persona.to_dict(), esperado)
    
    def test_str_representation(self):
        """Prueba la representación en string."""
        persona = (Persona()
                   .set_nombre("Ana Martínez")
                   .set_edad(28)
                   .build())
        
        str_persona = str(persona)
        self.assertIn("Ana Martínez", str_persona)
        self.assertIn("28", str_persona)
    
    def test_construccion_paso_a_paso(self):
        """Prueba la construcción paso a paso."""
        persona = Persona()
        persona.set_nombre("Pedro González")
        persona.set_edad(40)
        persona.set_email("pedro@example.com")
        resultado = persona.build()
        
        self.assertEqual(resultado.nombre, "Pedro González")
        self.assertEqual(resultado.edad, 40)
        self.assertEqual(resultado.email, "pedro@example.com")


if __name__ == '__main__':
    unittest.main()