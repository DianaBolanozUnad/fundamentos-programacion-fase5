# Nombre del estudiante: Diana Marcela Bolañoz Gómez
# Grupo: 213022_541
# Programa: Ingeniería de sistemas
# Código Fuente: autoría propia

def clasificarJornada(recurso):
    horasTrabajadas = 0

    for i in range(1, len(recurso)):
        horasTrabajadas += recurso[i]

    tipoJornada = "Horario estándar"
    if (horasTrabajadas > 40):
        tipoJornada = "Sobretiempo"
    
    return horasTrabajadas, tipoJornada

recursos = [
    ['Diana', 8, 8, 8, 8, 8],
    ['Christian', 8, 8, 9, 9, 8],
    ['Jehyson', 12, 12, 12, 8, 8],
    ['Alan', 8, 8, 8, 8, 8]
]

print("="*65)
print(f"| {'Empleado':<18} | {'Jornada':<20} | {'Horas trabajadas':<15} {'|':>2}")
print("="*65)

for recurso in recursos:
    nombre = recurso[0]
    horasTrabajadas, tipoJornada = clasificarJornada(recurso)

    print(f"| {nombre:<18} | {tipoJornada:<20} | {horasTrabajadas:<15} {'|':>3}")

print("="*65)