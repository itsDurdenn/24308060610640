from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('Calculadora.html')

@app.route('/calcular', methods=['POST'])
def calcular():
    peso = float(request.form['peso'])
    altura = float(request.form['altura'])
    edad = int(request.form['edad'])
    genero = request.form['genero']

    if genero == 'hombre':
        tmb = 10 * peso + 6.25 * altura - 5 * edad + 5
    else: 
        tmb = 10 * peso + 6.25 * altura - 5 * edad - 161

    return render_template('Resultado.html', tmb=round(tmb, 2))

if __name__ == '__main__':
    app.run(debug=True)