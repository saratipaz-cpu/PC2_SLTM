# EJ9_SLTM
# Una universidad quiere automatizar la validación para permitir que un estudiante realice su
# examen final. Se deben cumplir los siguientes requisitos:

# •Tener 75 puntos o más en promedio (operador de comparación).
# • Tener pagada su matrícula y estar activo en el sistema (operadores lógicos).
# • Verificar que su registro es el mismo que el de la base de datos (operador de identidad).
# • Verificar si su nombre está en la lista de alumnos autorizados (operador de pertenencia).

# EJERCICIO FINAL DE OPERADORES
# SLTM

# Datos del estudiante ingresados por el sistema
# SLTM
nombre_estudiante = "Sara Tipaz"
promedio = 78
matricula_pagada = True
activo = True

# Datos institucionales
# SLTM
estudiante_registrado = nombre_estudiante
registro_oficial = nombre_estudiante # Misma referencia
alumnos_autorizados = ["Sara Tipaz", "Carlos Mendez", "Ana Ruiz"]

# Validaciones
# SLTM
promedio_valido = promedio >= 75    # Operadores de Comprobacion
estado_valido = matricula_pagada and activo     # Operadores lógicos
mismo_registro = estudiante_registrado is registro_oficial  # Operadores de Identidad
autorizado = nombre_estudiante in alumnos_autorizados   # Operadores de Pertenencia

# Resultados
# SLTM
print("Promedio válido: ", promedio_valido)
print("Estado de cuenta y activo: ", estado_valido)
print("¿Es el mismo registro oficial?", mismo_registro)
print("¿Estaá en la lista de autorizados? ", autorizado)

# Validacion final combinada
# SLTM
puede_presentar_examen = promedio_valido and estado_valido and mismo_registro and autorizado
print("¿Puede presentar el examen final? ", puede_presentar_examen)