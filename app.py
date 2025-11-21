from flask import Flask, render_template, request, url_for, redirect
import json
import os
import re  # NUEVO IMPORT

app = Flask(__name__)
ARCHIVO_JSON = "reservas.json"


# NUEVA FUNCIÓN - Validación de nombres
def validar_nombre_huesped(nombre):
    """Valida que el nombre solo contenga letras, espacios y caracteres españoles"""
    if not nombre or not nombre.strip():
        return False
    patron = r'^[A-Za-zÁÉÍÓÚáéíóúÑñ\s]+$'
    return bool(re.match(patron, nombre.strip()))


class ReservaHotel:
    def __init__(self, huesped, noches, tarifa):
        self.huesped = huesped
        self.noches = noches
        self.tarifa = tarifa

    def calcular_total(self):
        return float(self.noches) * float(self.tarifa)

    def to_dict(self):
        return {
            "huesped": self.huesped,
            "noches": self.noches,
            "tarifa": self.tarifa,
            "total": self.calcular_total()
        }


def leer_reservas():
    if not os.path.exists(ARCHIVO_JSON):
        return []

    with open(ARCHIVO_JSON, "r", encoding="utf-8") as archivo:
        try:
            data = json.load(archivo)
            return data if isinstance(data, list) else []
        except json.JSONDecodeError:
            return []


def guardar_reservas(lista_reservas):
    with open(ARCHIVO_JSON, "w", encoding="utf-8") as archivo:
        json.dump(lista_reservas, archivo, ensure_ascii=False, indent=2)


@app.route('/', methods=['GET', 'POST'])
def index():
    reservas = leer_reservas()
    reserva_editar = None
    indice_editar = ""

    if request.method == 'POST':
        huesped = request.form['huesped']
        noches = request.form['noches']
        tarifa = request.form['tarifa']
        indice = request.form['indice']

        # VALIDACIÓN NUEVA - Nombre del huésped
        if not validar_nombre_huesped(huesped):
            print(f"Nombre inválido detectado en backend: {huesped}")
            return redirect(url_for("index"))

        # VALIDACIONES EXISTENTES - Números
        try:
            noches_num = int(noches)
            tarifa_num = float(tarifa)
            if noches_num <= 0 or tarifa_num <= 0:
                print("Valores numéricos deben ser positivos")
                return redirect(url_for("index"))
        except (ValueError, TypeError):
            print("Valores numéricos inválidos")
            return redirect(url_for("index"))

        if huesped and noches and tarifa:
            reserva = ReservaHotel(huesped, noches, tarifa)

            if indice:
                indx = int(indice)
                if 0 <= indx < len(reservas):
                    reservas[indx] = reserva.to_dict()
                    guardar_reservas(reservas)
            else:
                reservas.append(reserva.to_dict())
                guardar_reservas(reservas)

        return redirect(url_for("index"))

    if request.method == 'GET':
        edit = request.args.get('edit')
        if edit is not None:
            indx = int(edit)
            if 0 <= indx < len(reservas):
                reserva_editar = reservas[indx]
                indice_editar = indx

    return render_template('index2.html', reservas=reservas,
                           reserva_editar=reserva_editar,
                           indice_editar=indice_editar)


@app.route('/eliminar/<int:indice>', methods=["POST"])
def eliminar(indice):
    reservas = leer_reservas()
    if 0 <= indice < len(reservas):
        reservas.pop(indice)
        guardar_reservas(reservas)
    return redirect(url_for("index"))


@app.route('/ordenar')
def ordenar():
    reservas = leer_reservas()
    reservas.sort(key=lambda x: float(x['total']), reverse=True)
    guardar_reservas(reservas)
    return redirect(url_for("index"))


if __name__ == '__main__':
    app.run(debug=True)