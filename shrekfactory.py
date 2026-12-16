"""Programa de captación de datos en planta (ShrekFactory)."""

import json
from datetime import datetime
from tabulate import tabulate

ARCHIVO_str = "datos.json"
ESTADOS_tpl = ("operativa", "precaria", "fuera de línea")


# Datos
def fn_datos_iniciales_dict():
    """Crea los datos de ejemplo del programa.

    Returns:
        dict: Trabajadores, piezas, estaciones, vehículos, preguntas y
            listas vacías.
    """
    datos_dict = {
        "trabajadores": {
            "48372615A": {"nombre": "Álvaro", "apellidos": "Martín", "puesto": "Montador de chasis", "id_estacion": "1"},
            "72918463B": {"nombre": "Lucía", "apellidos": "García", "puesto": "Mecánica", "id_estacion": "2"},
            "39182746C": {"nombre": "Unai", "apellidos": "López", "puesto": "Montador de carrocería", "id_estacion": "3"},
            "58293617D": {"nombre": "Nerea", "apellidos": "Ruiz", "puesto": "Pintora", "id_estacion": "4"},
            "62847391E": {"nombre": "Ane", "apellidos": "Santos", "puesto": "Montadora de interiores", "id_estacion": "5"},
            "17482936F": {"nombre": "Iker", "apellidos": "Molina", "puesto": "Montador de ruedas", "id_estacion": "6"},
            "93826174G": {"nombre": "Marta", "apellidos": "Vega", "puesto": "Técnica de calidad", "id_estacion": "7"},
            "29374618K": {"nombre": "Jon", "apellidos": "Iglesias", "puesto": "Supervisor de producción", "id_estacion": None},
        },
        "piezas": {
            "1": {"nombre": "Chasis", "cantidad_disponible": 12, "cantidad_defectuosa": 1, "cantidad_minima": 3},
            "2": {"nombre": "Motor V8", "cantidad_disponible": 4, "cantidad_defectuosa": 0, "cantidad_minima": 2},
            "3": {"nombre": "Motor V12", "cantidad_disponible": 7, "cantidad_defectuosa": 1, "cantidad_minima": 2},
            "4": {"nombre": "Motor V10", "cantidad_disponible": 3, "cantidad_defectuosa": 0, "cantidad_minima": 1},
            "5": {"nombre": "Carrocería", "cantidad_disponible": 12, "cantidad_defectuosa": 0, "cantidad_minima": 3},
            "6": {"nombre": "Asiento", "cantidad_disponible": 36, "cantidad_defectuosa": 2, "cantidad_minima": 8},
            "7": {"nombre": "Rueda", "cantidad_disponible": 80, "cantidad_defectuosa": 2, "cantidad_minima": 20},
            "8": {"nombre": "Pintura", "cantidad_disponible": 18, "cantidad_defectuosa": 0, "cantidad_minima": 4},
            "9": {"nombre": "Sistema electrónico", "cantidad_disponible": 20, "cantidad_defectuosa": 1, "cantidad_minima": 5},
        },
        "estaciones": {
            "1": {"nombre": "Montaje del chasis", "orden": 1, "estado_estacion": ESTADOS_tpl[0],
                  "piezas": ["1"], "instrucciones": "Colocar y fijar el chasis."},
            "2": {"nombre": "Montaje del motor", "orden": 2, "estado_estacion": ESTADOS_tpl[0],
                  "piezas": ["2", "3", "4"], "instrucciones": "Montar el motor del modelo."},
            "3": {"nombre": "Montaje de la carrocería", "orden": 3, "estado_estacion": ESTADOS_tpl[0],
                  "piezas": ["5"], "instrucciones": "Ajustar los paneles exteriores."},
            "4": {"nombre": "Pintura", "orden": 4, "estado_estacion": ESTADOS_tpl[2],
                  "piezas": ["8"], "instrucciones": "Aplicar el kit de pintura."},
            "5": {"nombre": "Montaje del interior", "orden": 5, "estado_estacion": ESTADOS_tpl[0],
                  "piezas": ["6", "9"], "instrucciones": "Instalar asientos y electrónica."},
            "6": {"nombre": "Montaje de las ruedas", "orden": 6, "estado_estacion": ESTADOS_tpl[0],
                  "piezas": ["7"], "instrucciones": "Montar y apretar las ruedas."},
            "7": {"nombre": "Control de calidad", "orden": 7, "estado_estacion": ESTADOS_tpl[0],
                  "piezas": [], "instrucciones": "Revisar el vehículo completo."},
        },
        "vehiculos": {
            "VIN001": {"modelo": "Lamborghini Urus S", "estado_produccion": "Terminado"},
            "VIN002": {"modelo": "Lamborghini Revuelto", "estado_produccion": "En montaje"},
            "VIN003": {"modelo": "Lamborghini Sesto Elemento", "estado_produccion": "En montaje"},
            "VIN004": {"modelo": "Lamborghini Murciélago LP 640", "estado_produccion": "Pendiente"},
        },
        "unidades": {},
        "controles": [],
        "historial": [],
        "preguntas": [
            {"pregunta": "¿Cuántas horas mínimas debe haber entre el final de una jornada y el inicio de la siguiente?",
             "opciones": ["8 horas", "10 horas", "12 horas", "14 horas"], "correcta": 3,
             "explicacion": "El Estatuto de los Trabajadores exige un mínimo de 12 horas."},
            {"pregunta": "¿Cuántos días naturales de vacaciones anuales como mínimo tiene un trabajador?",
             "opciones": ["15 días", "21 días", "30 días", "40 días"], "correcta": 3,
             "explicacion": "Las vacaciones no pueden ser inferiores a 30 días naturales."},
            {"pregunta": "En una jornada continuada de más de 6 horas, ¿qué descanso mínimo corresponde?",
             "opciones": ["10 minutos", "15 minutos", "30 minutos", "1 hora"], "correcta": 2,
             "explicacion": "Se tiene derecho a un descanso mínimo de 15 minutos."},
            {"pregunta": "¿Qué descanso semanal mínimo ininterrumpido establece la ley?",
             "opciones": ["1 día", "Día y medio", "2 días", "3 días"], "correcta": 2,
             "explicacion": "El descanso semanal mínimo es de día y medio ininterrumpido."},
            {"pregunta": "¿Cómo se llama la ley que recoge los derechos y deberes básicos de los trabajadores?",
             "opciones": ["Código Civil", "Estatuto de los Trabajadores", "Ley de Sociedades", "Código Penal"],
             "correcta": 2,
             "explicacion": "Es el Estatuto de los Trabajadores."},
            {"pregunta": "¿Cuál es la jornada máxima ordinaria semanal, de promedio anual, según el Estatuto de los Trabajadores?",
             "opciones": ["35 horas", "37,5 horas", "40 horas", "45 horas"], "correcta": 3,
             "explicacion": "El máximo legal es de 40 horas semanales de promedio anual. La reducción a 37,5 horas no se ha aprobado."},
            {"pregunta": "¿Cuál es la edad mínima general para poder trabajar en España?",
             "opciones": ["14 años", "16 años", "18 años", "21 años"], "correcta": 2,
             "explicacion": "La edad mínima general para trabajar es de 16 años."},
            {"pregunta": "¿Cuál es el máximo de horas extraordinarias que se pueden realizar al año, en general?",
             "opciones": ["40 horas", "60 horas", "80 horas", "120 horas"], "correcta": 3,
             "explicacion": "El Estatuto de los Trabajadores fija un máximo de 80 horas extraordinarias al año."},
            {"pregunta": "¿Cuántos días de permiso retribuido corresponden por matrimonio?",
             "opciones": ["15 días naturales", "5 días naturales", "10 días naturales", "30 días naturales"], "correcta": 1,
             "explicacion": "El permiso por matrimonio es de 15 días naturales."},
            {"pregunta": "¿Cuál es la duración máxima del periodo de prueba de un técnico titulado, salvo que el convenio diga otra cosa?",
             "opciones": ["1 mes", "2 meses", "3 meses", "6 meses"], "correcta": 4,
             "explicacion": "Para técnicos titulados el máximo es de 6 meses. Para el resto, 2 meses."},
            {"pregunta": "¿Qué horas se consideran trabajo nocturno?",
             "opciones": ["De 20:00 a 04:00", "De 22:00 a 06:00", "De 00:00 a 08:00", "De 21:00 a 05:00"], "correcta": 2,
             "explicacion": "Se considera trabajo nocturno el realizado entre las 22:00 y las 06:00."},
            {"pregunta": "¿Quién es el responsable de garantizar la seguridad y la salud de los trabajadores en el trabajo?",
             "opciones": ["Solo el propio trabajador", "El sindicato", "La Seguridad Social", "La empresa"], "correcta": 4,
             "explicacion": "La empresa tiene el deber de proteger a sus trabajadores según la ley de prevención de riesgos laborales."},
            {"pregunta": "¿Qué es un convenio colectivo?",
             "opciones": ["Un acuerdo entre representantes de trabajadores y empresarios que regula las condiciones laborales",
                          "Un contrato individual firmado por un solo trabajador",
                          "Una ley aprobada por el Congreso",
                          "Un documento de la Seguridad Social"], "correcta": 1,
             "explicacion": "El convenio colectivo regula salarios, jornada, vacaciones y otras condiciones de un sector o empresa."},
            {"pregunta": "¿A partir de cuántos trabajadores en el centro de trabajo se elige un comité de empresa?",
             "opciones": ["25 o más", "50 o más", "10 o más", "100 o más"], "correcta": 2,
             "explicacion": "El comité de empresa se elige en centros con 50 o más trabajadores. En los más pequeños hay delegados de personal."},
            {"pregunta": "¿Cuántos días de salario por año trabajado corresponden, en general, de indemnización por despido improcedente?",
             "opciones": ["12 días", "20 días", "33 días", "45 días"], "correcta": 3,
             "explicacion": "La indemnización general es de 33 días por año trabajado, con un máximo de 24 mensualidades."},
            {"pregunta": "¿Qué debe registrar la empresa cada día según el Estatuto de los Trabajadores?",
             "opciones": ["Solo las horas extra", "La hora de inicio y de fin de la jornada de cada trabajador",
                          "Únicamente las vacaciones", "Solo las ausencias"], "correcta": 2,
             "explicacion": "El registro diario de jornada debe incluir el horario de inicio y finalización de cada persona."},
            {"pregunta": "¿Qué documento muestra el salario y las deducciones que recibe un trabajador cada mes?",
             "opciones": ["La nómina", "El finiquito", "El contrato de trabajo", "El parte de baja"], "correcta": 1,
             "explicacion": "La nómina es el recibo de salarios, donde aparecen el sueldo, las cotizaciones y las retenciones."},
            {"pregunta": "¿Qué permite el derecho a la desconexión digital?",
             "opciones": ["Trabajar solo desde casa", "Cobrar más por trabajar de noche",
                          "No atender comunicaciones laborales fuera de su horario de trabajo",
                          "Apagar los equipos de la empresa"], "correcta": 3,
             "explicacion": "Garantiza el descanso y evita responder correos o mensajes del trabajo fuera de la jornada."},
            {"pregunta": "¿Quién ingresa las cotizaciones a la Seguridad Social de un trabajador por cuenta ajena?",
             "opciones": ["El propio trabajador, en la declaración de la renta",
                          "La empresa, que retiene la parte del trabajador en la nómina",
                          "El sindicato", "El Ayuntamiento"], "correcta": 2,
             "explicacion": "La empresa ingresa la cuota completa, y descuenta del sueldo la parte que corresponde al trabajador."},
            {"pregunta": "¿Cuál es el máximo de horas de la jornada ordinaria diaria, salvo que el convenio establezca otra distribución?",
             "opciones": ["9 horas", "6 horas", "8 horas", "12 horas"], "correcta": 1,
             "explicacion": "La jornada ordinaria diaria no puede superar las 9 horas, salvo otra distribución pactada en convenio."},
        ],
    }
    return datos_dict


def fn_cargar_dict():
    """Lee los datos del archivo JSON.

    Returns:
        dict: Datos guardados, o los iniciales si no hay archivo.
    """
    try:
        with open(ARCHIVO_str, "r", encoding="utf-8") as archivo:
            return json.load(archivo)
    except FileNotFoundError:
        return fn_datos_iniciales_dict()


def fn_guardar(datos_dict):
    """Guarda los datos en el archivo JSON.

    Args:
        datos_dict (dict): Datos del programa.

    Returns:
        None
    """
    with open(ARCHIVO_str, "w", encoding="utf-8") as archivo:
        json.dump(datos_dict, archivo, indent=4, ensure_ascii=False)


# Funciones de Apoyo
def fn_pedir_texto_str(mensaje_str):
    """Pide un texto que no este vacio.
    
        Args:
            mensaje_str (str): Texto que se muestra al usuario.
    
        Returns:
            str: Texto escrito por el usuario.
        """
    while True:
        texto_str = input(mensaje_str).strip()
        if texto_str != "":
            return texto_str
        print("No puede quedar vacio")


def fn_pedir_numero_float(mensaje_str):
    """Pide un número.

        Args:
            mensaje_str (str): Texto que se muestra al usuario.

        Returns:
            float: Número escrito por el usuario.

        Raises:
            ValueError: Si lo escrito no es un número.
        """
    texto_str = fn_pedir_texto_str(mensaje_str).replace(",", ".")
    try:
        return float(texto_str)
    except ValueError:
        raise ValueError("Debes escribir un número")


def fn_ahora_str():
    """Obtiene la fecha y la hora actuales.
    
        Returns:
            str: Fecha y hora con el formato AAAA-MM-DD HH:MM:SS.
        """
    #el datetime.now() calcula la hora actual y el metodo .strftime() lo pasa a string
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def fn_identificar_operario_str(datos_dict):
    """Pide el DNI del operario al arrancar.

    Args:
        datos_dict (dict): Datos del programa.

    Returns:
        str: DNI del operario.
    """
    while True:
        dni_str = fn_pedir_texto_str("DNI del operario: ").upper()
        if dni_str in datos_dict["trabajadores"]:
            print("Bienvenido/a, ", datos_dict['trabajadores'][dni_str]['nombre'])
            return dni_str
        print("DNI no registrado")


def fn_elegir_estacion_str(datos_dict):
    """Muestra las estaciones y pide una.

        Args:
            datos_dict (dict): Datos del programa.

        Returns:
            str: Id de la estacion elegida.

        Raises:
            ValueError: Si la estacion no existe.
        """
    filas_lst = []
    for id_estacion_str, estacion_dict in datos_dict["estaciones"].items():
        filas_lst.append([id_estacion_str, estacion_dict["nombre"], estacion_dict["estado_estacion"]])
    print(tabulate(filas_lst, headers=["Id", "Estacion", "Estado"]))
    id_estacion_str = fn_pedir_texto_str("Id de la estación: ")
    if id_estacion_str not in datos_dict["estaciones"]:
        raise ValueError("La estacion no existe")
    return id_estacion_str


def fn_unidades_defectuosas_set(datos_dict):
    """Obtiene las unidades que han fallado alguna prueba.

    Args:
        datos_dict (dict): Datos del programa.

    Returns:
        set: Codigos de las unidades defectuosas.
    """
    #la estructura de controles deberia ser asi:
    #[
    #    {"codigo": "AB1", "apto": False},
    #    {"codigo": "CD1", "apto": True},
    #    ...
    #]
    defectuosas_set = set()
    for control_dict in datos_dict["controles"]:
        if not control_dict["apto"]:
            defectuosas_set.add(control_dict["codigo"])
    return defectuosas_set


def fn_filas_inventario_lst(datos_dict):
    """Prepara las filas del inventario para mostrarlas en una tabla.

    Args:
        datos_dict (dict): Datos del programa.

    Returns:
        list: Una lista por pieza con id, nombre, cantidades y aviso.
    """
    filas_lst = []
    for id_pieza_str, pieza_dict in datos_dict["piezas"].items():
        aviso_str = ""
        if pieza_dict["cantidad_disponible"] < pieza_dict["cantidad_minima"]:
            aviso_str = "PEDIR"
        filas_lst.append([id_pieza_str, pieza_dict["nombre"], pieza_dict["cantidad_disponible"],
                      pieza_dict["cantidad_defectuosa"], pieza_dict["cantidad_minima"], aviso_str])
    return filas_lst


# Piezas y Calidad
def fn_registrar_unidad(datos_dict, dni_str):
    """Registra una unidad de pieza con fecha, hora y operario.

        Args:
            datos_dict (dict): Datos del programa.
            dni_str (str): DNI del operario.

        Returns:
            None

        Raises:
            ValueError: Si el codigo ya existe o la pieza no es valida.
        """
    codigo_str = fn_pedir_texto_str("Codigo de marcaje: ").upper()
    if codigo_str in datos_dict["unidades"]:
            raise ValueError("Ese codigo ya esta registrado")

    id_estacion_str = fn_elegir_estacion_str(datos_dict)
    estacion_dict = datos_dict["estaciones"][id_estacion_str]
    if estacion_dict["estado_estacion"] == ESTADOS_tpl[2]:
            raise ValueError("La estacion esta fuera de linea")
    if not estacion_dict["piezas"]:
            raise ValueError("En esta estacion no se montan piezas")

    for id_pieza_str in estacion_dict["piezas"]:
            print(id_pieza_str, ".", datos_dict['piezas'][id_pieza_str]['nombre'])
    id_pieza_str = fn_pedir_texto_str("Id de la pieza: ")
    if id_pieza_str not in estacion_dict["piezas"]:
            raise ValueError("Esa pieza no se monta en esta estacion")
    pieza_dict = datos_dict["piezas"][id_pieza_str]
    if pieza_dict["cantidad_disponible"] == 0:
            raise ValueError("No quedan unidades de esa pieza en el inventario")

    bastidor_str = fn_pedir_texto_str("Nº de bastidor del vehiculo: ").upper()
    if bastidor_str not in datos_dict["vehiculos"]:
            raise ValueError("El vehiculo no existe")

    pieza_dict["cantidad_disponible"] -= 1
    datos_dict["unidades"][codigo_str] = {
            "id_pieza": id_pieza_str,
            "id_estacion": id_estacion_str,
            "num_bastidor": bastidor_str,
            "dni_operario": dni_str,
            "fecha_hora": fn_ahora_str(),
        }


def fn_control_calidad(datos_dict, dni_str):
    """Anota una medida y si la unidad es apta.

        Args:
            datos_dict (dict): Datos del programa.
            dni_str (str): DNI del operario.

        Returns:
            None

        Raises:
            ValueError: Si la unidad no existe.
        """
    codigo_str = fn_pedir_texto_str("Codigo de marcaje: ").upper()
    if codigo_str not in datos_dict["unidades"]:
            raise ValueError("Esa unidad no está registrada")

    prueba_str = fn_pedir_texto_str("Prueba realizada: ")
    valor_float = fn_pedir_numero_float("Valor medido: ")
    respuesta_str = fn_pedir_texto_str("¿Es apta? (si/no): ").lower()
    if respuesta_str not in ("si", "no"):
            raise ValueError("Responde si o no")

    ya_defectuosa_bool = codigo_str in fn_unidades_defectuosas_set(datos_dict)
    datos_dict["controles"].append({
            "codigo": codigo_str,
            "prueba": prueba_str,
            "valor_medido": valor_float,
            "apto": respuesta_str == "si",
            "dni_operario": dni_str,
            "fecha_hora": fn_ahora_str(),
        })
    if respuesta_str == "no" and not ya_defectuosa_bool:
            id_pieza_str = datos_dict["unidades"][codigo_str]["id_pieza"]
            datos_dict["piezas"][id_pieza_str]["cantidad_defectuosa"] += 1
    fn_guardar(datos_dict)
    print("Control guardado")


def fn_consultar_unidades(datos_dict):
    """Muestra las unidades y su estado de calidad.

        Args:
            datos_dict (dict): Datos del programa.

        Returns:
            None
        """
    if not datos_dict["unidades"]:
            print("Todavía no hay unidades registradas")
            return
    
    revisadas_set = set()
    for control_dict in datos_dict["controles"]:
            revisadas_set.add(control_dict["codigo"])
    defectuosas_set = fn_unidades_defectuosas_set(datos_dict)
    
    filas_lst = []
    for codigo_str, unidad_dict in datos_dict["unidades"].items():
            if codigo_str in defectuosas_set:
                calidad_str = "DEFECTUOSA"
            elif codigo_str in revisadas_set:
                calidad_str = "apta"
            else:
                calidad_str = "sin revisar"
            filas_lst.append([codigo_str,
                          datos_dict["piezas"][unidad_dict["id_pieza"]]["nombre"],
                          datos_dict["estaciones"][unidad_dict["id_estacion"]]["nombre"],
                          unidad_dict["num_bastidor"], unidad_dict["dni_operario"],
                          unidad_dict["fecha_hora"], calidad_str])
    cabecera_lst = ["Codigo", "Pieza", "Estacion", "Bastidor", "Operario", "Fecha", "Calidad"]
    print(tabulate(filas_lst, headers=cabecera_lst))


def fn_modificar_unidad(datos_dict):
    """Corrige los datos de una unidad.

    Args:
        datos_dict (dict): Datos del programa.

    Returns:
        None

    Raises:
        ValueError: Si la unidad no existe.
    """
    codigo_str = fn_pedir_texto_str("Codigo de marcaje: ").upper()
    if codigo_str not in datos_dict["unidades"]:
        raise ValueError("Esa unidad no esta registrada")
    unidad_dict = datos_dict["unidades"][codigo_str]

    print("1. Corregir la pieza")
    print("2. Corregir el vehiculo")
    opcion_str = fn_pedir_texto_str("Que quieres corregir? ")
    match opcion_str:
        case "1":
            validas_lst = datos_dict["estaciones"][unidad_dict["id_estacion"]]["piezas"]
            print("Piezas posibles:", ", ".join(validas_lst))
            nueva_str = fn_pedir_texto_str("Id de la pieza correcta: ")
            if nueva_str not in validas_lst:
                raise ValueError("Esa pieza no se monta en la estacion de la unidad")
            unidad_dict["id_pieza"] = nueva_str
        case "2":
            nuevo_str = fn_pedir_texto_str("Numero de bastidor correcto: ").upper()
            if nuevo_str not in datos_dict["vehiculos"]:
                raise ValueError("El vehiculo no existe")
            unidad_dict["num_bastidor"] = nuevo_str
        case _:
            raise ValueError("Opcion no valida")
    fn_guardar(datos_dict)
    print("Unidad corregida")


# Inventario
def fn_mostrar_inventario(datos_dict):
    """Muestra las existencias y avisa de los pedidos.

    Args:
        datos_dict (dict): Datos del programa.

    Returns:
        None
    """
    cabecera_lst = ["Id", "Pieza", "Disponibles", "Defectuosas", "Minimo", "Aviso"]
    print(tabulate(fn_filas_inventario_lst(datos_dict), headers=cabecera_lst, tablefmt="grid"))


def fn_entrada_piezas(datos_dict):
    """Suma al inventario las piezas recibidas.

    Args:
        datos_dict (dict): Datos del programa.

    Returns:
        None

    Raises:
        ValueError: Si la pieza no existe o la cantidad no es positiva.
    """
    fn_mostrar_inventario(datos_dict)
    id_pieza_str = fn_pedir_texto_str("Id de la pieza: ")
    if id_pieza_str not in datos_dict["piezas"]:
        raise ValueError("Esa pieza no existe")
    cantidad_float = fn_pedir_numero_float("Cantidad recibida: ")
    if cantidad_float <= 0 or not cantidad_float.is_integer():
        raise ValueError("La cantidad debe ser un numero entero positivo")
    datos_dict["piezas"][id_pieza_str]["cantidad_disponible"] += int(cantidad_float)
    fn_guardar(datos_dict)
    print("Entrada registrada")


# Estaciones
def fn_ver_ficha_estacion(datos_dict):
    """Muestra las instrucciones y piezas de una estación.
    
        Args:
            datos_dict (dict): Datos del programa.
    
        Returns:
            None
    
        Raises:
            ValueError: Si la estación no existe.
    """
    id_estacion_str = fn_elegir_estacion_str(datos_dict)
    estacion_dict = datos_dict["estaciones"][id_estacion_str]
    print(f"\n{estacion_dict['nombre']} (estado: {estacion_dict['estado_estacion']})")
    print(f"Instrucciones: {estacion_dict['instrucciones']}")
    
    piezas_lst = []
    for id_pieza_str in estacion_dict["piezas"]:
        piezas_lst.append(datos_dict["piezas"][id_pieza_str]["nombre"])
    print("Piezas:", ", ".join(piezas_lst) if piezas_lst else "ninguna")
    
    operarios_lst = []
    for trabajador_dict in datos_dict["trabajadores"].values():
        if trabajador_dict["id_estacion"] == id_estacion_str:
            operarios_lst.append(trabajador_dict["nombre"])
    print("Operarios:", ", ".join(operarios_lst) if operarios_lst else "ninguno")


def fn_cambiar_estado(datos_dict, dni_str):
    """Cambia el estado de una estacion y lo anota.

    Args:
        datos_dict (dict): Datos del programa.
        dni_str (str): DNI del operario.

    Returns:
        None

    Raises:
        ValueError: Si la estacion o el estado no son válidos.
    """
    id_estacion_str = fn_elegir_estacion_str(datos_dict)
    for numero_int, estado_str in enumerate(ESTADOS_tpl, start=1):
        print(f"  {numero_int}. {estado_str}")
    opcion_str = fn_pedir_texto_str("Nuevo estado: ")
    if opcion_str not in ("1", "2", "3"):
        raise ValueError("Estado no válido")
    nuevo_str = ESTADOS_tpl[int(opcion_str) - 1]

    datos_dict["estaciones"][id_estacion_str]["estado_estacion"] = nuevo_str
    datos_dict["historial"].append({
        "id_estacion": id_estacion_str,
        "estado": nuevo_str,
        "dni_operario": dni_str,
        "fecha_hora": fn_ahora_str(),
    })
    fn_guardar(datos_dict)
    print("Estado actualizado")


def fn_exportar_informe(datos_dict):
    """Genera un informe en un archivo .txt.
    
    Args:
        datos_dict (dict): Datos del programa.
    
    Returns:
        None
    """
    nombre_archivo_str = "informe_" + datetime.now().strftime("%Y%m%d_%H%M%S") + ".txt"
    filas_estaciones_lst = []
    for id_estacion_str, estacion_dict in datos_dict["estaciones"].items():
        filas_estaciones_lst.append([id_estacion_str, estacion_dict["nombre"], estacion_dict["estado_estacion"]])
    cabecera_lst = ["Id", "Pieza", "Disponibles", "Defectuosas", "Minimo", "Aviso"]
    
    with open(nombre_archivo_str, "w", encoding="utf-8") as archivo:
        archivo.write("INFORME DE PRODUCCION - SHREKFACTORY\n")
        archivo.write(f"Fecha: {fn_ahora_str()}\n\n")
        archivo.write("INVENTARIO\n")
        archivo.write(tabulate(fn_filas_inventario_lst(datos_dict), headers=cabecera_lst) + "\n\n")
        archivo.write("ESTACIONES\n")
        archivo.write(tabulate(filas_estaciones_lst, headers=["Id", "Estacion", "Estado"]) + "\n\n")
        archivo.write(f"Unidades registradas: {len(datos_dict['unidades'])}\n")
        archivo.write(f"Unidades defectuosas: {len(fn_unidades_defectuosas_set(datos_dict))}\n")
    print(f"Informe creado: {nombre_archivo_str}")


def fn_jugar(datos_dict):
    """Juego de preguntas sobre normativa laboral con nota final.

    Args:
        datos_dict (dict): Datos del programa.

    Returns:
        None
    """
    preguntas_lst = datos_dict["preguntas"]
    if not preguntas_lst:
        print("No hay preguntas disponibles")
        return

    aciertos_int = 0
    for numero_int, pregunta_dict in enumerate(preguntas_lst, start=1):
        print(f"\nPregunta {numero_int}/{len(preguntas_lst)}: {pregunta_dict['pregunta']}")
        for posicion_int, opcion_str in enumerate(pregunta_dict["opciones"], start=1):
            print(f"  {posicion_int}. {opcion_str}")
        respuesta_str = fn_pedir_texto_str("Tu respuesta: ")
        if respuesta_str == str(pregunta_dict["correcta"]):
            aciertos_int += 1
            print("¡Correcto!")
        else:
            print("Incorrecto.")
        print(pregunta_dict["explicacion"])

    nota_float = round(aciertos_int / len(preguntas_lst) * 10, 1)
    print(f"\nHas acertado {aciertos_int} de {len(preguntas_lst)}. Nota: {nota_float}/10")


# Principal
def fn_mostrar_menu():
    """Muestra el menú principal.

    Returns:
        None
    """
    print("\n===== FABRICA - MENU PRINCIPAL =====")
    print("-- Piezas y calidad --")
    print("1. Registrar unidad de pieza")
    print("2. Control de calidad")
    print("3. Consultar unidades")
    print("4. Modificar unidad")
    print("-- Inventario --")
    print("5. Ver inventario")
    print("6. Entrada de piezas")
    print("-- Estaciones --")
    print("7. Ver ficha de estación")
    print("8. Cambiar estado de estación")
    print("-- Otros --")
    print("9. Exportar informe")
    print("10. Juego de normativa laboral")
    print("0. Salir")


def fn_main():
    """Carga los datos y ejecuta el menu hasta salir.

    Returns:
        None
    """
    try:
        datos_dict = fn_cargar_dict()
    except json.JSONDecodeError:
        print("El archivo de datos esta dañado")
        return

    dni_str = fn_identificar_operario_str(datos_dict)

    while True:
        fn_mostrar_menu()
        opcion_str = input("Opcion: ").strip()

        try:
            match opcion_str:
                case "1":
                    fn_registrar_unidad(datos_dict, dni_str)
                case "2":
                    fn_control_calidad(datos_dict, dni_str)
                case "3":
                    fn_consultar_unidades(datos_dict)
                case "4":
                    fn_modificar_unidad(datos_dict)
                case "5":
                    fn_mostrar_inventario(datos_dict)
                case "6":
                    fn_entrada_piezas(datos_dict)
                case "7":
                    fn_ver_ficha_estacion(datos_dict)
                case "8":
                    fn_cambiar_estado(datos_dict, dni_str)
                case "9":
                    fn_exportar_informe(datos_dict)
                case "10":
                    fn_jugar(datos_dict)
                case "0":
                    print("Hasta pronto")
                    break
                case _:
                    print("Opcion no válida")
        except ValueError as error_exc:
            print(f"Error: {error_exc}")


fn_main()
