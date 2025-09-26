"""
Módulo core con la clase Persona implementando el patrón Builder.

Este módulo contiene la implementación principal de la librería,
incluyendo la clase Persona que utiliza el patrón de diseño Builder
para construir objetos de manera fluida y flexible.

Classes:
    Persona: Clase principal que implementa el patrón Builder
"""

from typing import Optional, Dict, Any
from .validators import ValidadorDatosPersonales, ValidadorDatosContacto


class Persona:
    """
    Clase Persona que implementa el patrón Builder.
    
    Permite construir objetos Persona de manera fluida estableciendo
    los datos personales y de contacto paso a paso, validando cada
    campo antes de asignarlo.
    
    Attributes:
        _nombre (str): Nombre de la persona
        _edad (int): Edad de la persona  
        _documento (str): Documento de identidad
        _email (str): Email de contacto
        _celular (str): Número de celular
        _direccion (str): Dirección de residencia
        _validador_personales: Instancia del validador de datos personales
        _validador_contacto: Instancia del validador de datos de contacto
    """
    
    def __init__(self):
        """Inicializa una nueva instancia de Persona."""
        self._nombre: Optional[str] = None
        self._edad: Optional[int] = None
        self._documento: Optional[str] = None
        self._email: Optional[str] = None
        self._celular: Optional[str] = None
        self._direccion: Optional[str] = None
        self._validador_personales = ValidadorDatosPersonales()
        self._validador_contacto = ValidadorDatosContacto()
    
    def set_nombre(self, nombre: str) -> 'Persona':
        """
        Establece el nombre de la persona.
        
        Args:
            nombre (str): Nombre a establecer
            
        Returns:
            Persona: La instancia actual para encadenar métodos
            
        Raises:
            ValueError: Si el nombre no es válido
        """
        if not self._validador_personales.validar_nombre(nombre):
            raise ValueError(f"Nombre inválido: '{nombre}'. Debe contener solo letras y espacios, con al menos 2 caracteres.")
        self._nombre = nombre.strip()
        return self
    
    def set_edad(self, edad: int) -> 'Persona':
        """
        Establece la edad de la persona.
        
        Args:
            edad (int): Edad a establecer
            
        Returns:
            Persona: La instancia actual para encadenar métodos
            
        Raises:
            ValueError: Si la edad no es válida
        """
        if not self._validador_personales.validar_edad(edad):
            raise ValueError(f"Edad inválida: {edad}. Debe ser un número entero entre 0 y 150.")
        self._edad = edad
        return self
    
    def set_documento(self, documento: str) -> 'Persona':
        """
        Establece el documento de identidad de la persona.
        
        Args:
            documento (str): Documento a establecer
            
        Returns:
            Persona: La instancia actual para encadenar métodos
            
        Raises:
            ValueError: Si el documento no es válido
        """
        if not self._validador_personales.validar_documento_identidad(documento):
            raise ValueError(f"Documento inválido: '{documento}'. Debe contener solo números y tener entre 7 y 10 dígitos.")
        self._documento = documento.strip()
        return self
    
    def set_email(self, email: str) -> 'Persona':
        """
        Establece el email de la persona.
        
        Args:
            email (str): Email a establecer
            
        Returns:
            Persona: La instancia actual para encadenar métodos
            
        Raises:
            ValueError: Si el email no es válido
        """
        if not self._validador_contacto.validar_email(email):
            raise ValueError(f"Email inválido: '{email}'. Debe tener un formato válido (ejemplo@dominio.com).")
        self._email = email.strip()
        return self
    
    def set_celular(self, celular: str) -> 'Persona':
        """
        Establece el celular de la persona.
        
        Args:
            celular (str): Celular a establecer
            
        Returns:
            Persona: La instancia actual para encadenar métodos
            
        Raises:
            ValueError: Si el celular no es válido
        """
        if not self._validador_contacto.validar_celular(celular):
            raise ValueError(f"Celular inválido: '{celular}'. Debe contener solo números y tener entre 10 y 15 dígitos.")
        self._celular = celular.strip()
        return self
    
    def set_direccion(self, direccion: str) -> 'Persona':
        """
        Establece la dirección de la persona.
        
        Args:
            direccion (str): Dirección a establecer
            
        Returns:
            Persona: La instancia actual para encadenar métodos
            
        Raises:
            ValueError: Si la dirección no es válida
        """
        if not self._validador_contacto.validar_direccion(direccion):
            raise ValueError(f"Dirección inválida: '{direccion}'. Debe tener al menos 5 caracteres y contener solo caracteres alfanuméricos válidos.")
        self._direccion = direccion.strip()
        return self
    
    def build(self) -> 'Persona':
        """
        Construye y valida la instancia de Persona.
        
        Realiza validaciones finales para asegurar que los datos
        mínimos requeridos están presentes.
        
        Returns:
            Persona: La instancia construida y validada
            
        Raises:
            ValueError: Si faltan datos obligatorios
        """
        # Validar que al menos el nombre esté presente (campo obligatorio)
        if self._nombre is None:
            raise ValueError("El nombre es obligatorio para construir una Persona.")
        
        return self
    
    def to_dict(self) -> Dict[str, Any]:
        """
        Convierte la instancia de Persona a un diccionario.
        
        Returns:
            Dict[str, Any]: Diccionario con los datos de la persona
        """
        return {
            "nombre": self._nombre,
            "edad": self._edad,
            "documento": self._documento,
            "email": self._email,
            "celular": self._celular,
            "direccion": self._direccion
        }
    
    def __str__(self) -> str:
        """
        Representación en cadena de la persona.
        
        Returns:
            str: Representación textual de la persona
        """
        datos = []
        if self._nombre:
            datos.append(f"Nombre: {self._nombre}")
        if self._edad is not None:
            datos.append(f"Edad: {self._edad}")
        if self._documento:
            datos.append(f"Documento: {self._documento}")
        if self._email:
            datos.append(f"Email: {self._email}")
        if self._celular:
            datos.append(f"Celular: {self._celular}")
        if self._direccion:
            datos.append(f"Dirección: {self._direccion}")
        
        return f"Persona({', '.join(datos)})"
    
    def __repr__(self) -> str:
        """
        Representación técnica de la persona.
        
        Returns:
            str: Representación técnica de la persona
        """
        return self.__str__()
    
    # Propiedades de solo lectura para acceder a los datos
    @property
    def nombre(self) -> Optional[str]:
        """str: Nombre de la persona (solo lectura)"""
        return self._nombre
    
    @property
    def edad(self) -> Optional[int]:
        """int: Edad de la persona (solo lectura)"""
        return self._edad
    
    @property
    def documento(self) -> Optional[str]:
        """str: Documento de la persona (solo lectura)"""
        return self._documento
    
    @property
    def email(self) -> Optional[str]:
        """str: Email de la persona (solo lectura)"""
        return self._email
    
    @property
    def celular(self) -> Optional[str]:
        """str: Celular de la persona (solo lectura)"""
        return self._celular
    
    @property
    def direccion(self) -> Optional[str]:
        """str: Dirección de la persona (solo lectura)"""
        return self._direccion