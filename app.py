from flask import Flask, render_template, request, redirect, url_for
from database import get_connection

app = Flask(__name__)

# LISTAR PRODUCTOS
@app.route('/')
def index():
    conn = get_connection()
    productos = conn.execute('SELECT * FROM productos').fetchall()
    conn.close()
    return render_template('index.html', productos=productos)

# FORMULARIO NUEVO
@app.route('/nuevo')
def nuevo():
    return render_template('form.html', producto=None)

# GUARDAR PRODUCTO
@app.route('/guardar', methods=['POST'])
def guardar():
    nombre = request.form['nombre']
    categoria = request.form['categoria']
    precio = request.form['precio']
    stock = request.form['stock']

    conn = get_connection()
    conn.execute(
        'INSERT INTO productos (nombre, categoria, precio, stock) VALUES (?, ?, ?, ?)',
        (nombre, categoria, precio, stock)
    )
    conn.commit()
    conn.close()
    return redirect(url_for('index'))

# EDITAR PRODUCTO
@app.route('/editar/<int:id>')
def editar(id):
    conn = get_connection()
    producto = conn.execute('SELECT * FROM productos WHERE id=?', (id,)).fetchone()
    conn.close()
    return render_template('form.html', producto=producto)

# ACTUALIZAR PRODUCTO
@app.route('/actualizar/<int:id>', methods=['POST'])
def actualizar(id):
    nombre = request.form['nombre']
    categoria = request.form['categoria']
    precio = request.form['precio']
    stock = request.form['stock']

    conn = get_connection()
    conn.execute('''
        UPDATE productos
        SET nombre=?, categoria=?, precio=?, stock=?
        WHERE id=?
    ''', (nombre, categoria, precio, stock, id))
    conn.commit()
    conn.close()
    return redirect(url_for('index'))

# ELIMINAR PRODUCTO
@app.route('/eliminar/<int:id>')
def eliminar(id):
    conn = get_connection()
    conn.execute('DELETE FROM productos WHERE id=?', (id,))
    conn.commit()
    conn.close()
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)