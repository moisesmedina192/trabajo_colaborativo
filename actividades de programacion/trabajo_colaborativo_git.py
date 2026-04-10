# =========================================
# TRABAJO COLABORATIVO - GIT (EJERCICIOS)
# =========================================

print("Ejercicio 1: ¿Para qué se utiliza principalmente Git?")
print("Git se utiliza para registrar cambios, saber quién los hizo y recuperar versiones anteriores.")


print("\nEjercicio 2: Diferencia entre repositorio local y remoto")

repositorio_local = "Mi computadora"
repositorio_remoto = "GitHub"

print("Repositorio local:", repositorio_local)
print("Repositorio remoto:", repositorio_remoto)


print("\nEjercicio 3: Buenas prácticas de commit")

commits = ["Cambio pequeño 1", "Corrección error", "Nueva función"]

for commit in commits:
    print("Commit realizado:", commit)


print("\nEjercicio 4: ¿Qué es un commit?")

commit = {
    "mensaje": "Se agregó login",
    "autor": "Desarrollador",
    "version": "1.0"
}

print("Commit guardado:", commit)


print("\nEjercicio 5: Uso de ramas")

rama_principal = "main"
rama_nueva = "feature-login"

print("Rama principal:", rama_principal)
print("Nueva rama:", rama_nueva)


print("\nEjercicio 6: Clonar repositorio")

repositorio = "https://github.com/proyecto.git"
print("Clonando repositorio:", repositorio)


print("\nEjercicio 7: GitHub Desktop")

print("GitHub Desktop permite gestionar repositorios de forma visual")


print("\nEjercicio 8: Pull cambios remotos")

cambios_remotos = True

if cambios_remotos:
    print("Ejecutando pull para actualizar repositorio")


print("\nEjercicio 9: Commit y Push")

commit = True
push = True

if commit and push:
    print("Cambios subidos al repositorio remoto")


print("\nEjercicio 10: Repositorio público o privado")

repositorio_publico = True

if repositorio_publico:
    print("Repositorio público")
else:
    print("Repositorio privado")


print("\nEjercicio 11: Uso de ramas")

branch = "feature-nueva"
print("Trabajando en rama:", branch)


print("\nEjercicio 12: Pull vs Fetch")

def fetch():
    print("Fetch: descarga cambios sin fusionar")

def pull():
    print("Pull: descarga y fusiona cambios")

fetch()
pull()


print("\nEjercicio 13: Merge")

rama1 = ["login"]
rama2 = ["registro"]

merge = rama1 + rama2
print("Merge realizado:", merge)


print("\nEjercicio 14: Conflicto")

dev1 = "codigo A"
dev2 = "codigo B"

if dev1 != dev2:
    print("Conflicto detectado")


print("\nEjercicio 15: Branch")

branch = {
    "nombre": "feature",
    "tipo": "desarrollo"
}

print("Branch:", branch["nombre"])
