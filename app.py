
from decimal import Decimal, InvalidOperation

from flask import Flask, render_template, request, redirect, url_for
from database import get_connection, init_db

app = Flask(__name__)
init_db()


def listar_servicos():
    connection = get_connection()

    try:
        return connection.execute(
            "SELECT * FROM servicos ORDER BY id DESC"
        ).fetchall()

    finally:
        connection.close()


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/servicos", methods=["GET", "POST"])
def servicos():
    if request.method == "POST":
        descricao = request.form.get("descricao", "").strip()
        preco = request.form.get("preco", "").strip()
        duracao = request.form.get("duracao", "").strip()

        try:
            preco_decimal = Decimal(preco.replace(",", "."))

            if not preco_decimal.is_finite():
                raise ValueError()

            if not 1 <= len(descricao) <= 150:
                raise ValueError()

            if preco_decimal < 0:
                raise ValueError()

            if preco_decimal != preco_decimal.quantize(Decimal("0.01")):
                raise ValueError()

            preco_centavos = int(preco_decimal * 100)
            duracao_minutos = int(duracao)

            if not 0 <= preco_centavos <= 9223372036854775807:
                raise ValueError()

            if not 0 < duracao_minutos <= 9223372036854775807:
                raise ValueError()

        except (ValueError, InvalidOperation):
            return render_template(
                "servicos.html",
                erro="Preencha os campos corretamente.",
                servicos=listar_servicos()
            ), 400

        connection = get_connection()

        try:
            connection.execute(
                """
                INSERT INTO servicos
                    (descricao, preco_centavos, duracao_minutos)
                VALUES (?, ?, ?)
                """,
                (descricao, preco_centavos, duracao_minutos)
            )
            connection.commit()

        finally:
            connection.close()

        return redirect(url_for("servicos", sucesso=1))

    return render_template(
        "servicos.html",
        sucesso=request.args.get("sucesso") == "1",
        servicos=listar_servicos()
    )


if __name__ == "__main__":
    app.run()
