from flask import Flask, render_template, abort, redirect, url_for

# Инициализация
# __name__ указывает Flask, где искать базовые директории проекта (например, папку templates).
app = Flask(__name__)

# у каждого процесса будет своя копия массива, и данные рассинхронизируются.
recipes = [
    {"title": "Котость", "calories": "Обычная котость", "protein": "Я милый",
     "img": "koti.jpg"},
    {"title": "Спящая котость", "calories": "Котость которая спит", "protein": "Хр-р-рр-р",
     "img": "spi.jpg"},
    {"title": "Шотландско-Вислоухая котость", "calories": "Котость другой породы", "protein": "У меня забавные ушки",
     "img": "cvet.jpg"},
    {"title": "Президент-котость", "calories": "Котость с высшей должностью", "protein": "Призываю Черемшу помощником моим!",
     "img": "president.jpg"},
    {"title": "Смеющаяся котость", "calories": "Котость которая смеётся", "protein": "Хахахахха",
     "img": "haha.jpg"},
    {"title": "Смеющаяся котость 2.0", "calories": "Котость сильно смеётся", "protein": "ХХАХАХХАХАХАХхА, смифняфка!",
     "img": "hehe.jpg"},
    {"title": "Черемша", "calories": "Котость с ушами", "protein": "Всё делали не спеша, без суеты!",
     "img": "cher.png"},
    {"title": "Планета-котость", "calories": "Огромная котость", "protein": "Я съем тебя!",
     "img": "plan_cok.jpg"},
    {"title": "Паук-котость", "calories": "Котость скрещенная с пауком", "protein": "Пришёл в Молочное, а молока нету!",
     "img": "pay.jpg"},
    {"title": "Мануся", "calories": "Котость-манул плавает", "protein": "Это не Муся, я Мануся!",
     "img": "manus.jpg"},
    {"title": "Куки", "calories": "Котость плавает", "protein": "Я Куки, я не Муся!",
     "img": "kyk.jpg"},
]
corms = [
    {"title": "Рыба", "calories": "Обычная, красная рыба", "protein": "7/10",
     "img": "ryba.jpg"},
    {"title": "Паштет", "calories": "Тушёный, запечённый паштет", "protein": "7/10",
     "img": "pash.jpg"},
    {"title": "Корм Royal-Canin", "calories": "Сухой корм для кошек", "protein": "9/10",
     "img": "rols.png"},
    {"title": "Кошачья мята", "calories": "Мята для кошек", "protein": "11/10",
     "img": "mta.jpg"} ]

# Decorator для root endpoint. Привязывает URL '/' к view function index().
@app.route('/')
def menu():
    return render_template("menu.html")
@app.route('/index.html')
def index():
    return redirect(url_for('show_recipe',r_id=0))
@app.route('/corm.html')
def corm_index():
    return redirect(url_for('corm_recipe',h_id=0))
@app.route('/goodbuy.html')
def good_av():
    return render_template('/goodbuy.html')

# Dynamic endpoint. <int:r_id> — встроенный type converter (роутер Werkzeug).
# Захватывает часть URL и кастует в integer. Если передать string (например, /recipe/abc), Flask кинет 404 до вызова функции.
@app.route('/recipe/<int:r_id>')
def show_recipe(r_id):
    # Bounds checking. Если index out of range — прерываем request и отдаем HTTP 404 (Not Found).
    if r_id < 0 or r_id >= len(recipes):
        abort(404)

    # Fetch данных из mock DB.
    recipe = recipes[r_id]

    # Вычисляем next index циклично , чтобы зациклить навигацию.
    next_id = (r_id + 1) % len(recipes)

    # Передача данных в template engine (Jinja2).
    # Flask ищет 'index.html' строго в директории /templates.
    # kwargs (recipe=recipe, next_id=next_id) пробрасываются в render context шаблона.
    return render_template('index.html', recipe=recipe, next_id=next_id)

@app.route('/corm/<int:h_id>')
def corm_recipe(h_id):
    # Bounds checking. Если index out of range — прерываем request и отдаем HTTP 404 (Not Found).
    if h_id < 0 or h_id >= len(corms):
        abort(404)

    # Fetch данных из mock DB.
    recipe = corms[h_id]

    # Вычисляем next index циклично , чтобы зациклить навигацию.
    next_id = (h_id + 1) % len(corms)

    # Передача данных в template engine (Jinja2).
    # Flask ищет 'index.html' строго в директории /templates.
    # kwargs (recipe=recipe, next_id=next_id) пробрасываются в render context шаблона.
    return render_template('corm.html', recipe=recipe, next_id=next_id)


if __name__ == '__main__':
    # Запуск встроенного dev server
    # Строго для локальной разработки (debug=True включает auto-reload и traceback в браузере).
    app.run(debug=True)