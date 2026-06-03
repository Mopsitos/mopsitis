from flask import Flask, render_template, abort, redirect, url_for

# Инициализация
# __name__ указывает Flask, где искать базовые директории проекта (например, папку templates).
app = Flask(__name__)

# у каждого процесса будет своя копия массива, и данные рассинхронизируются.
recipes = [
    {"title": "Мэйн-кун", "calories": "Бурый, серый, белый", "protein": "Самый огромный домашний котик", "fat": "Тяжёлый уход", "carb": "Ласковый и милый",
     "img": "meyn_kun.jpg"},
    {"title": "Сиамская", "calories": "Белый, бежевый, коричневый", "protein": "Самый игрый домашний котик", "fat": "Очень активный", "carb": "Игрывый и смешной",
     "img": "siam.jpg"},
    {"title": "Шотландско-Вислоухая", "calories": "Их очень много :)", "protein": "Забавные ушки", "fat": "Независимая кошка", "carb": "Независимая и общительная",
     "img": "skot.jpg"},
    {"title": "Сфинкс", "calories": "Розовый, бежевый", "protein": "Без шерсти :()", "fat": "Нечего не понимает!", "carb": "Крутой и лысый",
     "img": "sfin.jpg"},
    {"title": "Русская-голубая", "calories": "Серая", "protein": "Голубые глаза (ляпотаа)", "fat": "Папа подпущу, а брата ни ногой!",
     "carb": "Привязанный и чувствительный",
     "img": "rus_golub.jpg"},
    {"title": "Норвежская-Лесная", "calories": "Их очень много :)", "protein": "Большой котик", "fat": "Барсик, ты уже в дверь не пролезаешь!",
     "carb": "Большой и добрый (доброта в сердечко не уместилась :))",
     "img": "norv_les.jpg"},
]

# Decorator для root endpoint. Привязывает URL '/' к view function index().
@app.route('/')
def index():
    # Отдает HTTP 302 Redirect.
    # url_for('show_recipe', r_id=0) динамически билдит URL /recipe/0, опираясь на название функции, а не хардкодит строку.
    return redirect(url_for('show_recipe', r_id=0))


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


if __name__ == '__main__':
    # Запуск встроенного dev server
    # Строго для локальной разработки (debug=True включает auto-reload и traceback в браузере).
    app.run(debug=True)