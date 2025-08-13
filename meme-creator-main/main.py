#Импорт
from flask import Flask, render_template, request, send_from_directory


app = Flask(__name__)

#Результаты формы
@app.route('/', methods=['GET','POST'])
def index():
    if request.method == 'POST':
        # получаем выбранное изображение
        selected_image = request.form.get('image-selector')

        # Задание №2.Получаем текст
        text_top = request.form.get('textTop')
        text_Bottom = request.form.get('textBottom')
        # Задание №3. Получаем расположение текста
        text_topY = request.form.get('textTop_y')
        text_BottomY = request.form.get('textBottom_y')

        # Задание №3. Получаем цвет текста
        select_color = request.form.get('color-selector')

        return render_template('index.html', 
                               # отображаем выбранное изображение
                               selected_image=selected_image, 
                               text_Bottom = text_Bottom,
                               text_top = text_top,
                               text_BottomY = text_BottomY,
                               text_topY = text_topY,
                               select_color = select_color
                               # Задание №2. Отображаем текст
                               

                               # Задание №3. Отображаем цвет 
                               
                               
                               #Задание №3. Отоброжаем расположение текста

                               )
    else:
        # отображаем первое изображение по умолчанию
        return render_template('index.html', selected_image='logo.svg')


@app.route('/static/img/<path:path>')
def serve_images(path):
    return send_from_directory('static/img', path)

app.run(debug=True)
