from clasepersona import persona
from docente import docente
from estudiante import estudiante

estudiantes = [
    estudiante(
        "Pablo",
        "Alvarado",
        21,
        "0107961674",
        "0963286704",
        "pablofernandoal2005@gmail.com",
        "Lope de Atienza y juan de sama",
        "TDSU",
        [10, 9, 8, 7, 7],
    ),
    estudiante(
        "Kevin",
        "Chicaiza",
        21,
        "1234567890",
        "0963286704",
        "kevi@gmail.com",
        "Parque de la madre",
        "TDSU",
        [10, 9, 8, 7, 7],
    ),
    estudiante(
        "Steven",
        "Ortiz",
        21,
        "2654789135",
        "0963286704",
        "steven@gmail.com",
        "av.americas",
        "TDSU",
        [10, 9, 8, 7, 7],
    ),
    estudiante(
        "Daniela",
        "Corte",
        21,
        "0159874632",
        "0963286704",
        "daniela@gmail.com",
        "Miraflores",
        "TDSU",
        [10, 9, 8, 7, 7],
    ),
    estudiante(
        "Gerard",
        "Perez",
        21,
        "1123697854",
        "0963286704",
        "gerard@gmail.com",
        "Parque el dragon",
        "TDSU",
        [10, 9, 8, 7, 7],
    ),
]

docentes = [
    docente(
        "Veronica",
        "Chimbo",
        35,
        "1105050775",
        "0997258681",
        "vchimboc@gmail.com",
        "av.loja",
        "POOII",
        20,
    ),
    docente(
        "Veronica",
        "Segarra",
        42,
        "0104589632",
        "0984512369",
        "vsegarra@gmail.com",
        "El Batan",
        "Base de Datos",
        25,
    ),
    docente(
        "Diana",
        "Romero",
        29,
        "0106987412",
        "0991234567",
        "dromero@gmail.com",
        "Totoracocha",
        "Estadistica",
        18,
    ),
    docente(
        "Carmen",
        "Tacuri",
        50,
        "0102345678",
        "0987654321",
        "ctacuri@gmail.com",
        "Ricaurte",
        "Desarrollo web",
        30,
    ),
    docente(
        "Iliana",
        "Tinoco",
        38,
        "0108741256",
        "0995412368",
        "itinoco@gmail.com",
        "Misicata",
        "Expresion Oral y escrita",
        22,
    ),
]

print("--- ESTUDIANTES ---")
for e in estudiantes:
    print(e.nombre, "-", e)
    print(e.validar_Edad())

print("\n--- DOCENTES ---")
for d in docentes:
    print(d.nombre, "-", d)
    print(d.validar_Edad())
    print(d.calcular_salario())
