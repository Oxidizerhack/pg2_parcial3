"""
Ejemplo de uso de la librería jhonny_antoni_quispe_mamani_pg2_tecba.

Este archivo demuestra cómo utilizar las diferentes funcionalidades
de la librería para crear y validar objetos Persona.
"""

from src.jhonny_antoni_quispe_mamani_pg2_tecba import Persona, ValidadorDatosPersonales, ValidadorDatosContacto


def ejemplo_basico():
    """Ejemplo básico de uso del patrón Builder."""
    print("=== Ejemplo Básico ===")
    
    try:
        # Crear una persona con todos los datos
        persona = (Persona()
                   .set_nombre("Juan Carlos Pérez")
                   .set_edad(30)
                   .set_documento("12345678")
                   .set_email("juan.perez@example.com")
                   .set_celular("1234567890")
                   .set_direccion("Av. Corrientes 1234, CABA")
                   .build())
        
        print("Persona creada exitosamente:")
        print(persona)
        print(f"\nDatos en formato diccionario:")
        print(persona.to_dict())
        
    except ValueError as e:
        print(f"Error al crear persona: {e}")


def ejemplo_construccion_paso_a_paso():
    """Ejemplo de construcción paso a paso."""
    print("\n=== Ejemplo Construcción Paso a Paso ===")
    
    # Crear una persona paso a paso
    persona = Persona()
    
    # Establecer datos personales
    print("Estableciendo datos personales...")
    persona.set_nombre("María Elena García")
    persona.set_edad(25)
    persona.set_documento("87654321")
    
    # Establecer datos de contacto
    print("Estableciendo datos de contacto...")
    persona.set_email("maria.garcia@university.edu")
    persona.set_celular("9876543210")
    persona.set_direccion("Calle San Martín 567, Rosario")
    
    # Finalizar construcción
    print("Finalizando construcción...")
    persona_completa = persona.build()
    
    print("Persona construida:")
    print(persona_completa)


def ejemplo_manejo_errores():
    """Ejemplo de manejo de errores de validación."""
    print("\n=== Ejemplo Manejo de Errores ===")
    
    casos_error = [
        ("Nombre inválido", lambda: Persona().set_nombre("123")),
        ("Edad inválida", lambda: Persona().set_nombre("Juan").set_edad(-5)),
        ("Email inválido", lambda: Persona().set_nombre("Juan").set_email("email-malo")),
        ("Sin nombre", lambda: Persona().set_edad(25).build()),
    ]
    
    for descripcion, caso in casos_error:
        try:
            caso()
            print(f"❌ {descripcion}: No se detectó el error")
        except ValueError as e:
            print(f"✅ {descripcion}: {e}")


def ejemplo_validadores_independientes():
    """Ejemplo de uso de validadores por separado."""
    print("\n=== Ejemplo Validadores Independientes ===")
    
    # Validador de datos personales
    validador_personal = ValidadorDatosPersonales()
    print("Pruebas de validador personal:")
    print(f"Nombre 'Ana Martínez': {validador_personal.validar_nombre('Ana Martínez')}")
    print(f"Edad 25: {validador_personal.validar_edad(25)}")
    print(f"Documento '12345678': {validador_personal.validar_documento_identidad('12345678')}")
    
    # Validador de datos de contacto
    validador_contacto = ValidadorDatosContacto()
    print("\nPruebas de validador de contacto:")
    print(f"Email 'test@example.com': {validador_contacto.validar_email('test@example.com')}")
    print(f"Celular '1234567890': {validador_contacto.validar_celular('1234567890')}")
    print(f"Dirección 'Calle 123': {validador_contacto.validar_direccion('Calle 123')}")


def ejemplo_construccion_condicional():
    """Ejemplo de construcción condicional basada en datos disponibles."""
    print("\n=== Ejemplo Construcción Condicional ===")
    
    def crear_persona_desde_datos(datos_dict):
        """Crea una persona a partir de un diccionario de datos."""
        persona = Persona().set_nombre(datos_dict['nombre'])
        
        if 'edad' in datos_dict:
            persona.set_edad(datos_dict['edad'])
        
        if 'documento' in datos_dict:
            persona.set_documento(datos_dict['documento'])
        
        if 'email' in datos_dict:
            persona.set_email(datos_dict['email'])
        
        if 'celular' in datos_dict:
            persona.set_celular(datos_dict['celular'])
        
        if 'direccion' in datos_dict:
            persona.set_direccion(datos_dict['direccion'])
        
        return persona.build()
    
    # Datos de ejemplo con diferentes campos disponibles
    casos = [
        {
            'nombre': 'Carlos López',
            'edad': 35,
            'email': 'carlos@example.com'
        },
        {
            'nombre': 'Laura Fernández',
            'documento': '11223344',
            'celular': '5555555555',
            'direccion': 'Av. Libertador 999'
        },
        {
            'nombre': 'Roberto Silva'
        }
    ]
    
    for i, datos in enumerate(casos, 1):
        try:
            persona = crear_persona_desde_datos(datos)
            print(f"Caso {i}: {persona}")
        except ValueError as e:
            print(f"Caso {i} - Error: {e}")


def ejemplo_acceso_propiedades():
    """Ejemplo de acceso a las propiedades de una persona."""
    print("\n=== Ejemplo Acceso a Propiedades ===")
    
    persona = (Persona()
               .set_nombre("Diego Armando")
               .set_edad(60)
               .set_documento("10101010")
               .set_email("diego@sports.com")
               .build())
    
    print("Accediendo a propiedades individuales:")
    print(f"Nombre: {persona.nombre}")
    print(f"Edad: {persona.edad}")
    print(f"Documento: {persona.documento}")
    print(f"Email: {persona.email}")
    print(f"Celular: {persona.celular}")  # None porque no se estableció
    print(f"Dirección: {persona.direccion}")  # None porque no se estableció


if __name__ == "__main__":
    print("🚀 Ejemplos de uso de la librería jhonny_antoni_quispe_mamani_pg2_tecba")
    print("=" * 70)
    
    ejemplo_basico()
    ejemplo_construccion_paso_a_paso()
    ejemplo_manejo_errores()
    ejemplo_validadores_independientes()
    ejemplo_construccion_condicional()
    ejemplo_acceso_propiedades()
    
    print("\n✅ Todos los ejemplos ejecutados correctamente!")