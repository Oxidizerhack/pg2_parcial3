"""
Módulo de validadores para datos personales y de contacto.

Este módulo contiene las clases base y especializadas para validar
diferentes tipos de datos como números, letras, datos personales y
datos de contacto.

Classes:
    ValidadorBase: Clase base con métodos de validación genéricos
    ValidadorDatosPersonales: Validador especializado para datos personales
    ValidadorDatosContacto: Validador especializado para datos de contacto
"""

import re
from typing import bool


class ValidadorBase:
    """
    Clase base para validaciones genéricas.
    
    Proporciona métodos básicos de validación que pueden ser utilizados
    por las clases especializadas.
    """
    
    @staticmethod
    def validar_solo_numeros(valor: str) -> bool:
        """
        Valida que la cadena contenga solo números.
        
        Args:
            valor (str): Cadena a validar
            
        Returns:
            bool: True si contiene solo números, False en caso contrario
        """
        if not isinstance(valor, str) or not valor:
            return False
        return valor.isdigit()
    
    @staticmethod
    def validar_solo_letras(valor: str) -> bool:
        """
        Valida que la cadena contenga solo letras y espacios.
        
        Args:
            valor (str): Cadena a validar
            
        Returns:
            bool: True si contiene solo letras y espacios, False en caso contrario
        """
        if not isinstance(valor, str) or not valor:
            return False
        return re.match(r'^[a-zA-ZáéíóúÁÉÍÓÚñÑ\s]+$', valor) is not None
    
    @staticmethod
    def validar_alfanumerico(valor: str) -> bool:
        """
        Valida que la cadena contenga solo caracteres alfanuméricos.
        
        Args:
            valor (str): Cadena a validar
            
        Returns:
            bool: True si contiene solo alfanuméricos, False en caso contrario
        """
        if not isinstance(valor, str) or not valor:
            return False
        return valor.replace(" ", "").isalnum()


class ValidadorDatosPersonales(ValidadorBase):
    """
    Validador especializado para datos personales.
    
    Hereda de ValidadorBase y proporciona métodos específicos
    para validar edad, nombre y documento de identidad.
    """
    
    def validar_edad(self, edad: int) -> bool:
        """
        Valida que la edad sea un número entero válido entre 0 y 150.
        
        Args:
            edad (int): Edad a validar
            
        Returns:
            bool: True si la edad es válida, False en caso contrario
        """
        if not isinstance(edad, int):
            return False
        return 0 <= edad <= 150
    
    def validar_nombre(self, nombre: str) -> bool:
        """
        Valida que el nombre contenga solo letras y espacios.
        Utiliza el método validar_solo_letras de la clase base.
        
        Args:
            nombre (str): Nombre a validar
            
        Returns:
            bool: True si el nombre es válido, False en caso contrario
        """
        if not isinstance(nombre, str) or len(nombre.strip()) < 2:
            return False
        return self.validar_solo_letras(nombre.strip())
    
    def validar_documento_identidad(self, documento: str) -> bool:
        """
        Valida que el documento de identidad contenga solo números
        y tenga entre 7 y 10 dígitos.
        Utiliza el método validar_solo_numeros de la clase base.
        
        Args:
            documento (str): Documento a validar
            
        Returns:
            bool: True si el documento es válido, False en caso contrario
        """
        if not isinstance(documento, str):
            return False
        documento_limpio = documento.strip().replace(".", "").replace(",", "")
        return (self.validar_solo_numeros(documento_limpio) and 
                7 <= len(documento_limpio) <= 10)


class ValidadorDatosContacto(ValidadorBase):
    """
    Validador especializado para datos de contacto.
    
    Hereda de ValidadorBase y proporciona métodos específicos
    para validar email, celular y dirección.
    """
    
    def validar_email(self, email: str) -> bool:
        """
        Valida que el email tenga un formato válido.
        
        Args:
            email (str): Email a validar
            
        Returns:
            bool: True si el email es válido, False en caso contrario
        """
        if not isinstance(email, str) or not email:
            return False
        patron_email = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return re.match(patron_email, email.strip()) is not None
    
    def validar_celular(self, celular: str) -> bool:
        """
        Valida que el celular contenga solo números y tenga entre 10 y 15 dígitos.
        Utiliza el método validar_solo_numeros de la clase base.
        
        Args:
            celular (str): Celular a validar
            
        Returns:
            bool: True si el celular es válido, False en caso contrario
        """
        if not isinstance(celular, str):
            return False
        celular_limpio = celular.strip().replace(" ", "").replace("-", "").replace("(", "").replace(")", "")
        return (self.validar_solo_numeros(celular_limpio) and 
                10 <= len(celular_limpio) <= 15)
    
    def validar_direccion(self, direccion: str) -> bool:
        """
        Valida que la dirección contenga caracteres alfanuméricos válidos.
        Utiliza el método validar_alfanumerico de la clase base.
        
        Args:
            direccion (str): Dirección a validar
            
        Returns:
            bool: True si la dirección es válida, False en caso contrario
        """
        if not isinstance(direccion, str) or len(direccion.strip()) < 5:
            return False
        # Permitir caracteres alfanuméricos, espacios, comas, puntos y guiones
        patron_direccion = r'^[a-zA-Z0-9áéíóúÁÉÍÓÚñÑ\s,.#-]+$'
        return re.match(patron_direccion, direccion.strip()) is not None