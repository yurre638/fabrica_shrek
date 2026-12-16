# ShrekFactory

Programa de consola para la captación de datos en planta de una fábrica de automoción. Proyecto del Reto 3 de ShrekFactory (Grupo Shrek: Erik Alzas, Valentina Álvarez, Ibon Guzmán y Oier Yurre).

Permite:

- Registrar las piezas que se montan en cada vehículo, con operario, fecha y hora.
- Anotar controles de calidad y detectar unidades defectuosas.
- Consultar el inventario, con aviso cuando hay que pedir más piezas.
- Ver y cambiar el estado de las estaciones (operativa, precaria o fuera de línea).
- Exportar un informe en `.txt`.
- Jugar a un test sobre normativa laboral.

## Requisitos

- **Python 3.10 o superior**, porque usa `match/case`. Se puede comprobar con `python --version` o `py --version`.
- **Git**, para descargar el repositorio.

## Instalación

Abre una terminal (CMD o PowerShell en Windows) y ejecuta:

```
git clone https://github.com/yurre638/fabrica_shrek.git
cd fabrica_shrek
```

### 1. Crear el entorno virtual

Windows:

```
py -m venv venv
```

Mac o Linux:

```
python3 -m venv venv
```

### 2. Activar el entorno virtual

Windows (CMD):

```
venv\Scripts\activate
```

Windows (PowerShell):

```
venv\Scripts\activate
```

Si PowerShell dice que la ejecución de scripts está deshabilitada, ejecuta primero esto y vuelve a activar:

```
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

Mac o Linux:

```
source venv/bin/activate
```

Cuando el entorno está activo, aparece `(venv)` al principio de la línea.

### 3. Instalar las dependencias

```
pip install -r requirements.txt
```

## Ejecución

Con el entorno activo:

```
python shrekfactory.py
```

Si `python` no funciona en Windows, prueba con `py shrekfactory.py`.

Para salir del programa, elige la opción `0` del menú.

## Primeros pasos

- Al arrancar pide un DNI. Puedes usar el de prueba **48372615A** (Álvaro) o cualquiera de los trabajadores incluidos en el programa.
- La primera vez se crea el archivo `datos.json` con los datos de ejemplo. A partir de ahí, todo lo que hagas se guarda en él.
- Para volver a empezar de cero, cierra el programa y borra `datos.json`.

## Estructura del proyecto

| Archivo | Descripción |
| --- | --- |
| `shrekfactory.py` | Programa principal |
| `requirements.txt` | Paquetes necesarios (`tabulate`) |
| `.gitignore` | Archivos que Git no sube |
| `datos.json` | Datos del programa (se genera al ejecutarlo, no se sube a Git) |

## Problemas frecuentes

| Problema | Solución |
| --- | --- |
| `No se encontró Python` | Instala Python desde python.org y marca **Add python.exe to PATH**, o usa `py` en vez de `python` |
| `ModuleNotFoundError: tabulate` | El entorno virtual no está activo o falta `pip install -r requirements.txt` |
| `KeyError` al arrancar | Tienes un `datos.json` antiguo: bórralo y vuelve a ejecutar |
| Las tildes salen mal en CMD | Escribe `chcp 65001` antes de ejecutar el programa |
