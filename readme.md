# Proyecto POO en Python

Este proyecto es una demostración simple de Programación Orientada a Objetos (POO) en Python. Contiene una jerarquía de clases que modela seres vivos, mamíferos y personas, junto con sus atributos y comportamientos principales.

---

## 🔧 Estructura del proyecto

- `main.py`: punto de entrada del proyecto. Importa las clases y ejecuta una demostración de creación y uso de objetos.
- `seres_vivos/ser_vivo.py`: define la clase base `SerVivo` con atributos comunes y métodos generales.
- `mamiferos/mamifero.py`: define la clase `Mamifero`, que hereda de `SerVivo` y agrega comportamiento de mamífero.
- `personas/persona.py`: define la clase `Persona`, que hereda de `Mamifero` y añade atributos y comportamientos específicos de las personas.

---

## 🧠 Conceptos ilustrados

- Herencia simple y encadenada
- Reutilización de código a través de `super()`
- Polimorfismo básico con métodos `mostrar_info()` y `alimentarse()`
- Organización modular del código en paquetes y subpaquetes

---

## 📁 Descripción de las clases

### `SerVivo`
Archivo: `seres_vivos/ser_vivo.py`

Atributos:
- `nombre`
- `edad`
- `especie`
- `habitat`
- `vivo`

Métodos:
- `alimentarse()`
- `respirar()`
- `mostrar_info()`

### `Mamifero`
Archivo: `mamiferos/mamifero.py`

Hereda de `SerVivo` y agrega:
- `tipo_pelo`
- `gestacion_meses`
- `amantar`

Métodos adicionales:
- `dar_a_luz()`
- `mostrar_info()` (extiende la versión de la clase base)

### `Persona`
Archivo: `personas/persona.py`

Hereda de `Mamifero` y añade:
- `idioma`
- `ocupacion`

Métodos específicos:
- `alimentarse()`
- `comunicarse()`
- `trabajar()`
- `mostrar_info()` (extiende la versión de la clase base)

---

## 🚀 Cómo ejecutar

1. Abre una terminal en la carpeta del proyecto:
   ```bash
   cd c:/Users/Ada-Amarillo/Documents/poo_python
   ```
2. Ejecuta el archivo principal:
   ```bash
   python main.py
   ```

Esto mostrará en consola una demostración de creación de instancias de cada clase y la impresión de su información.

---

## 🧪 Salida esperada

Al ejecutar `main.py`, se crea y muestra información para:

1. Un `SerVivo` llamado `Apamate`
2. Un `Mamifero` llamado `Firulais`
3. Una `Persona` llamada `Ada`

Cada bloque de salida incluye atributos y el estado de cada objeto.

---

## 💡 Ideas para extender

- Añadir nuevos tipos de seres vivos, como `Ave`, `Reptil` o `Pez`
- Implementar métodos adicionales como `moverse()` o `dormir()` para cada clase
- Usar composición junto con herencia para modelar características más complejas
- Agregar pruebas unitarias con `unittest` o `pytest`

---

## 📌 Notas

Este proyecto está pensado como ejemplo educativo para entender cómo funciona la herencia en Python usando módulos y paquetes. La implementación usa clases simples y métodos claros para facilitar su comprensión.
