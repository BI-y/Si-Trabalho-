from flask import render_template, request, redirect, url_for
from app import app, db
from app.models import Restaurante, Local


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/locais', methods=['GET', 'POST'])
def locais():
    if request.method == 'POST':
        novo = Local(
            nome=request.form['nome'],
            zona=request.form['zona'],
            descricao=request.form['descricao']
        )
        db.session.add(novo)
        db.session.commit()
        return redirect(url_for('locais'))
    lista_locais = Local.query.all()
    return render_template('locais.html', locais=lista_locais)


@app.route('/apagar_local/<int:id>', methods=['POST'])
def apagar_local(id):
    local = Local.query.get_or_404(id)
    db.session.delete(local)
    db.session.commit()
    return redirect(url_for('locais'))


@app.route('/editar_local/<int:id>', methods=['GET', 'POST'])
def editar_local(id):
    local = Local.query.get_or_404(id)
    if request.method == 'POST':
        local.nome = request.form['nome']
        local.zona = request.form['zona']
        local.descricao = request.form['descricao']
        db.session.commit()
        return redirect(url_for('locais'))
    return render_template('editar_local.html', local=local)


@app.route('/gastronomia')
def gastronomia():
    lista_restaurantes = Restaurante.query.all()
    return render_template('gastronomia.html', restaurantes=lista_restaurantes)


@app.route('/restaurantes', methods=['GET', 'POST'])
def restaurantes():
    if request.method == 'POST':
        novo = Restaurante(
            nome=request.form['nome'],
            zona=request.form['zona'],
            especialidade=request.form['especialidade'],
            preco=request.form['preco']
        )
        db.session.add(novo)
        db.session.commit()
        return redirect(url_for('restaurantes'))
    lista_restaurantes = Restaurante.query.all()
    return render_template('restaurantes.html', restaurantes=lista_restaurantes)


@app.route('/apagar_restaurante/<int:id>', methods=['POST'])
def apagar_restaurante(id):
    restaurante = Restaurante.query.get_or_404(id)
    db.session.delete(restaurante)
    db.session.commit()
    return redirect(url_for('restaurantes'))


@app.route('/editar_restaurante/<int:id>', methods=['GET', 'POST'])
def editar_restaurante(id):
    restaurante = Restaurante.query.get_or_404(id)
    if request.method == 'POST':
        restaurante.nome = request.form['nome']
        restaurante.zona = request.form['zona']
        restaurante.especialidade = request.form['especialidade']
        restaurante.preco = request.form['preco']
        db.session.commit()
        return redirect(url_for('restaurantes'))
    return render_template('editar_restaurante.html', restaurante=restaurante)
