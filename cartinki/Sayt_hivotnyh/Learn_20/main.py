from flask import Flask, render_template, redirect, url_for

app = Flask(__name__)

heroes = [
    {
        "name": "Шиншилла",
        "alias": "Грызун",
        "power": 10,
        "abilities": ["Зубы у этих грызунов растут практически всю жизнь.", "Прыжок шиншилл в высоту может достигать двух метров.", "Они не любят воду и купаются только в песке."],
        "color": "#5e5d5d",
        "img": "shinsh.jpg",
        "description": "Милый и дружелюбный питомец-кусака."
    },
    {
        "name": "Хорек",
        "alias": "Грызун",
        "power": 9,
        "abilities": ["Новорожденный хорек — размером с чайную ложку.", "Они — маленькие неуклюжки.", "Они обожают танцевать."],
        "color": "#7a3a09",
        "img": "hor.jpg",
        "description": "Очень умный и игривый грызун."
    },
    {
        "name": "Хомяк",
        "alias": "Грызун",
        "power": 8,
        "abilities": ["Существует около 19 видов хомяков.", "Хомяки имеют плохое зрение", "Хомяки запрещены на Гавайях"],
        "color": "#8f857e",
        "img": "homa.jpg",
        "description": "Запасливый и смешной обжора."
    },
    {
        "name": "Морская свинка",
        "alias": "Грызун",
        "power": 7,
        "abilities": ["Морские свинки — социальные животные.", "У морских свинок острое зрение и обоняние.", "Четыре пальца спереди, три сзади."],
        "color": "#aa0505",
        "img": "mors.jpg",
        "description": "Миролюбивая и общительная трусишка."
    },
    {
        "name": "Черепаха",
        "alias": "Рептилия",
        "power": 8,
        "abilities": ["Панцирь — часть скелета черепахи.", "Более 350 видов.","Мастера задержки дыхания."],
        "color": "#345c2f",
        "img": "cherepa.jpg",
        "description": "Медлительные и беззаботные ходячие домики."
    },
    {
        "name": "Бородатая агама",
        "alias": "Рептилия",
        "power": 8,
        "abilities": ["Слюна бородатой агамы содержит слабый яд.", "Язык-липучка.","Они слышат, но без ушей."],
        "color": "#8a6500",
        "img": "borodat.jpg",
        "description": "Большие и добрые ящерицы."
    },
    {
        "name": "Канарейка",
        "alias": "Птица",
        "power": 7,
        "abilities": ["Существует около 120 видов.", "Положительно влияет на человеческую психику.", "В Башкирии есть населенный пункт, который носит название “Канарейка”."],
        "color": "#e0c475",
        "img": "kanarek.jpg",
        "description": "Певчие и талантливые птички."
    },
    {
        "name": "Гуппи",
        "alias": "Рыба",
        "power": 6,
        "abilities": ["Живорождение, а не икра.", "Гуппи видят ультрафиолет.","Живут в воде любой температуры."],
        "color": "#7d74db",
        "img": "guppi.jpg",
        "description": "Быстрые и красивые рыбки-первооткрыватели."
    }
]

@app.route('/')
def index():
    return redirect(url_for('show_hero', h_id=0))

@app.route('/hero/<int:h_id>')
def show_hero(h_id):
    if h_id >= len(heroes):
        return redirect(url_for('show_hero', h_id=0))
    hero = heroes[h_id]
    next_id = (h_id + 1) % len(heroes)
    return render_template('index.html', hero=hero, next_id=next_id)

if __name__ == '__main__':
    app.run(debug=True)