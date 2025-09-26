# Librería jhonny_antoni_quispe_mamani_pg2_tecba

Una librería Python para validación de datos personales y de contacto utilizando el patrón de diseño Builder.

## Descripción

Esta librería proporciona herramientas para validar y construir objetos de tipo Persona de manera fluida y segura. Incluye validadores especializados para datos personales y de contacto, implementados siguiendo buenas prácticas de programación orientada a objetos.

## Características

- **Patrón Builder**: Construcción fluida y flexible de objetos Persona
- **Validación robusta**: Validadores especializados para diferentes tipos de datos
- **Arquitectura modular**: Separación clara entre validadores y lógica de negocio
- **Documentación completa**: Código bien documentado con ejemplos de uso
- **Type hints**: Soporte completo para sugerencias de tipo

## Instalación

### Desde TestPyPI

```bash
pip install -i https://test.pypi.org/simple/ jhonny-antoni-quispe-mamani-pg2-tecba
```

### Desde código fuente

```bash
git clone <url-del-repositorio>
cd jhonny_antoni_quispe_mamani_pg2_tecba
pip install -e .
```

### Para desarrollo

```bash
git clone <url-del-repositorio>
cd jhonny_antoni_quispe_mamani_pg2_tecba
pip install -e .[dev]
```

## Guía de uso

### Importación básica

```python
from jhonny_antoni_quispe_mamani_pg2_tecba import Persona
```

### Ejemplo básico de uso

```python
from jhonny_antoni_quispe_mamani_pg2_tecba import Persona

# Crear una persona usando el patrón Builder
persona = (Persona()
           .set_nombre("Juan Pérez")
           .set_edad(30)
           .set_documento("12345678")
           .set_email("juan.perez@example.com")
           .set_celular("1234567890")
           .set_direccion("Calle Falsa 123, Ciudad")
           .build())

# Acceder a los datos
print(persona)  # Muestra todos los datos de la persona
print(f"Nombre: {persona.nombre}")
print(f"Email: {persona.email}")

# Convertir a diccionario
datos = persona.to_dict()
print(datos)
```

### Ejemplo con construcción paso a paso

```python
from jhonny_antoni_quispe_mamani_pg2_tecba import Persona

# Crear una persona paso a paso
persona = Persona()

# Establecer datos personales
persona.set_nombre("María García")
persona.set_edad(25)
persona.set_documento("87654321")

# Establecer datos de contacto
persona.set_email("maria.garcia@example.com")
persona.set_celular("9876543210")

# Finalizar construcción
persona_completa = persona.build()
print(persona_completa)
```

### Manejo de errores

```python
from jhonny_antoni_quispe_mamani_pg2_tecba import Persona

try:
    persona = (Persona()
               .set_nombre("123")  # Esto generará un error
               .build())
except ValueError as e:
    print(f"Error de validación: {e}")
```

## Interfaces de la API

### Clase Persona

La clase principal que implementa el patrón Builder para construir objetos Persona.

#### Métodos de construcción

- `set_nombre(nombre: str) -> Persona`: Establece el nombre (obligatorio)
- `set_edad(edad: int) -> Persona`: Establece la edad (0-150)
- `set_documento(documento: str) -> Persona`: Establece el documento (7-10 dígitos)
- `set_email(email: str) -> Persona`: Establece el email (formato válido)
- `set_celular(celular: str) -> Persona`: Establece el celular (10-15 dígitos)
- `set_direccion(direccion: str) -> Persona`: Establece la dirección (mín. 5 caracteres)
- `build() -> Persona`: Construye y valida la instancia final

#### Propiedades de acceso (solo lectura)

- `nombre: Optional[str]`: Nombre de la persona
- `edad: Optional[int]`: Edad de la persona
- `documento: Optional[str]`: Documento de identidad
- `email: Optional[str]`: Email de contacto
- `celular: Optional[str]`: Número de celular
- `direccion: Optional[str]`: Dirección de residencia

#### Métodos utilitarios

- `to_dict() -> Dict[str, Any]`: Convierte la instancia a diccionario
- `__str__() -> str`: Representación en cadena legible
- `__repr__() -> str`: Representación técnica

### Validadores disponibles

#### ValidadorBase

Clase base con métodos de validación genéricos:

- `validar_solo_numeros(valor: str) -> bool`
- `validar_solo_letras(valor: str) -> bool`
- `validar_alfanumerico(valor: str) -> bool`

#### ValidadorDatosPersonales

Validador especializado para datos personales:

- `validar_edad(edad: int) -> bool`
- `validar_nombre(nombre: str) -> bool`
- `validar_documento_identidad(documento: str) -> bool`

#### ValidadorDatosContacto

Validador especializado para datos de contacto:

- `validar_email(email: str) -> bool`
- `validar_celular(celular: str) -> bool`
- `validar_direccion(direccion: str) -> bool`

## Ejemplos avanzados

### Uso de validadores por separado

```python
from jhonny_antoni_quispe_mamani_pg2_tecba import ValidadorDatosPersonales, ValidadorDatosContacto

# Validar datos personales
validador_personal = ValidadorDatosPersonales()
print(validador_personal.validar_nombre("Juan Pérez"))  # True
print(validador_personal.validar_edad(25))  # True

# Validar datos de contacto
validador_contacto = ValidadorDatosContacto()
print(validador_contacto.validar_email("test@example.com"))  # True
print(validador_contacto.validar_celular("1234567890"))  # True
```

### Construcción condicional

```python
from nombre_apellido_pg2_tecba import Persona

def crear_persona_desde_datos(datos_dict):
    persona = Persona().set_nombre(datos_dict['nombre'])
    
    if 'edad' in datos_dict:
        persona.set_edad(datos_dict['edad'])
    
    if 'email' in datos_dict:
        persona.set_email(datos_dict['email'])
    
    return persona.build()

# Usar la función
datos = {
    'nombre': 'Carlos López',
    'edad': 35,
    'email': 'carlos@example.com'
}

persona = crear_persona_desde_datos(datos)
print(persona)
```

## Requisitos

- Python >= 3.8
- No tiene dependencias externas en tiempo de ejecución

## Desarrollo

### Configuración del entorno de desarrollo

```bash
# Clonar el repositorio
git clone <url-del-repositorio>
cd nombre_apellido_pg2_tecba

# Crear entorno virtual
python -m venv venv
source venv/bin/activate  # En Windows: venv\Scripts\activate

# Instalar dependencias de desarrollo
pip install -e .[dev]
```

### Ejecutar pruebas

```bash
pytest
```

### Construir el paquete

```bash
python -m build
```

## Contribución

1. Fork del repositorio
2. Crear rama para la nueva funcionalidad (`git checkout -b feature/nueva-funcionalidad`)
3. Commit de los cambios (`git commit -am 'Agregar nueva funcionalidad'`)
4. Push a la rama (`git push origin feature/nueva-funcionalidad`)
5. Crear Pull Request

## Licencia

Este proyecto está licenciado bajo la Licencia MIT - ver el archivo [LICENSE](LICENSE) para detalles.

## Autor

**Jhonny Antoni Quispe Mamani**
- Email: jhonnyantoquispe@gmail.com
- GitHub: [@Oxidizerhack](https://github.com/Oxidizerhack)

## Changelog

### v0.0.1 (2025-09-25)
- Versión inicial
- Implementación del patrón Builder para la clase Persona
- Validadores especializados para datos personales y de contacto
- Documentación completa y ejemplos de uso