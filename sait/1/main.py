from flask import Flask, render_template, redirect, url_for

app = Flask(__name__)

# Добавили поля img и description
menu_items = [
    {"name": "Пионы", "price": 450, "img": "pn.jpg", "desc": "Летняя красота."},
    {"name": "Розы", "price": 200, "img": "rz.jpg", "desc": "Классика праздников."},
    {"name": "Лилии", "price": 350, "img": "lil.jpg", "desc": "Белоснежные красавицы."},
    {"name": "Гвоздики", "price": 150, "img": "gv.png", "desc": "Победный подарок."}
]
emp = [
    {"name": "Котость обыкновенная", "class": "Волонтер", "img": "kt.jpg", "desc": "Крутой, всегда поможет!"},
    {"name": "Крутая котость", "class": "Флорист", "img": "fkt.jpg", "desc": "Вот уже как год работает, да всё молодец!"},
    {"name": "Лучшая котость", "class": "Лучший флорист", "img": "lkt.jpg", "desc": "Собирает цветы аж в море, и скидку дать может!"},
    {"name": "Главная котость", "class": "Основатель цветочного магазина", "img": "gkt.jpg", "desc": "Без него бы ничего не было!"}
]


@app.route('/')
def home():
    return render_template('home.html')


@app.route('/menu/<int:item_id>')
def menu(item_id):
    if item_id >= len(menu_items):
        return redirect(url_for('menu', item_id=0))

    item = menu_items[item_id]
    next_id = (item_id + 1) % len(menu_items)
    prev_id = (item_id - 1) % len(menu_items)

    return render_template('menu.html', item=item, next_id=next_id, prev_id=prev_id)


# Исправлено: ссылка на меню теперь ведет на первый элемент (id=0)
@app.route('/menu')
def menu_redirect():
    return redirect(url_for('menu', item_id=0))

@app.route('/empl/<int:item_id>')
def empl(item_id):
    if item_id >= len(emp):
        return redirect(url_for('menu', item_id=0))

    item = emp[item_id]
    next_id = (item_id + 1) % len(emp)
    prev_id = (item_id - 1) % len(emp)

    return render_template('emp.html', item=item, next_id=next_id, prev_id=prev_id)


# Исправлено: ссылка на меню теперь ведет на первый элемент (id=0)
@app.route('/empl')
def empl_redirect():
    return redirect(url_for('empl', item_id=0))

@app.route('/humans')
def humans():
    return render_template('humans.html')


if __name__ == '__main__':
    app.run(debug=True)