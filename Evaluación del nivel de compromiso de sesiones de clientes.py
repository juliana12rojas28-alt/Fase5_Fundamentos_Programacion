
def clasificar_compromiso(duracion, clics):
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"


def generar_informe(sesiones):
    print("\nINFORME DE COMPROMISO DE SESIONES")
    print("---------------------------------")
    print(f'{"ID del cliente":<18}{"Clasificación":<15}')
    print("---------------------------------")

    for sesion in sesiones:
        id_cliente = sesion[0]
        duracion = sesion[1]
        clics = sesion[2]

        clasificacion = clasificar_compromiso(duracion, clics)

        print(f"{id_cliente:<18}{clasificacion:<15}")


def main():
    sesiones = [
        [101, 220, 12],
        [102, 45, 2],
        [103, 120, 5],
        [104, 200, 6],
        [105, 50, 10]
    ]

    generar_informe(sesiones)


if __name__ == "__main__":
    main()

