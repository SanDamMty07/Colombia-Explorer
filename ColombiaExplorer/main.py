import httpx

URL = "https://api-colombia.com/api/v1/Department"
def validar (idp, departamentos):
    return any(departamento['id'] == idp for departamento in departamentos)
                

def obtenerDep():
    try:
        respuesta = httpx.get(URL, timeout=10)
        print(f"Response status code: {respuesta.status_code}")
        respuesta.raise_for_status()
        departamentos = respuesta.json()

        for departamento in departamentos:
            print(
                f"El ID del departamento {departamento['name']} "
                f"es: {departamento['id']}"
            )
        def funciona():
            idp = int(
                input("Ingrese el ID del departamento que desea consultar: ")
            )
           
            existe = validar(idp, departamentos)
            while not existe:
                print(f"No existe un departamento con el ID {idp}.")
                idp = int(
                    input("Ingrese el ID del departamento que desea consultar: ")
                )
                existe = validar(idp, departamentos)
            else:
                consulta = httpx.get(f"{URL}/{idp}", timeout=10)
                consulta.raise_for_status()
                departamento = consulta.json()

                print(
                    f"La población del departamento {departamento['name']} "
                    f"es {departamento['population']}"
                )
                return departamento
        funciona()
    except (httpx.HTTPError, ValueError, KeyError) as error:
        print(f"Error al obtener departamentos: {error}")
        return None


if __name__ == "__main__":
    obtenerDep()