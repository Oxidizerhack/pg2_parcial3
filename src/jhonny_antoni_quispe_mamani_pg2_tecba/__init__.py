"""
Librería básica para validación de datos personales y de contacto con patrón Builder.

Esta librería proporciona herramientas para validar datos personales y de contacto
utilizando validadores especializados y un patrón Builder para la construcción de
objetos Persona.

Módulos:
    - core: Contiene la clase principal Persona con patrón Builder
    - validators: Contiene las clases de validación especializadas

Ejemplo de uso básico:
    from jhonny_antoni_quispe_mamann_pg2_tecba.core import Persona
    
    persona = (Persona()
               .set_nombre("Juan")
               .set_edad(25)
               .set_documento("12345678")
               .set_email("juan@example.com")
               .set_celular("1234567890")
               .set_direccion("Calle 123")
               .build())
"""

__version__ = "0.0.1"
__author__ = "Jhonny Antoni Quispe Mamani"
__email__ = "jhonnyantoquispe@gmail.com"

from .core import Persona
from .validators import ValidadorBase, ValidadorDatosPersonales, ValidadorDatosContacto

__all__ = [
    "Persona",
    "ValidadorBase", 
    "ValidadorDatosPersonales",
    "ValidadorDatosContacto"
]