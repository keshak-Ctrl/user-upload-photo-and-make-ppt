from flask import Flask, render_template, request, redirect
import os
from PIL import Image
from datetime import datetime

app = Flask(__name__)

UPLOAD_FOLDER = 'static/uploads'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

def convert_to_16_9(input_path, output_path):
    img = Image.open(input_path)

    target_ratio = 16 / 9
    width, height = img.size
    current_ratio = width / height

    if current_ratio > target_ratio:
        new_width = int(height * target_ratio)
        left = (width - new_width) // 2
        img = img.crop((left, 0, left + new_width, height))
    else:
        new_height = int(width / target_ratio)
        top = (height - new_height) // 2
        img = img.crop((0, top, width, top + new_height))

    img = img.resize((1920, 1080))
    img.save(output_path)

@app.route('/', methods=['GET', 'POST'])
def upload():
    if request.method == 'POST':
        file = request.files['photo']

        if file:
            filename = datetime.now().strftime("%Y%m%d%H%M%S") + ".jpg"
            temp_path = os.path.join(UPLOAD_FOLDER, "temp_" + filename)
            final_path = os.path.join(UPLOAD_FOLDER, filename)

            file.save(temp_path)
            convert_to_16_9(temp_path, final_path)
            os.remove(temp_path)

    return render_template('upload.html')

@app.route('/slideshow')
def slideshow():
    images = os.listdir(UPLOAD_FOLDER)
    images.sort(reverse=True)
    return render_template('slideshow.html', images=images)

if __name__ == '__main__':
    app.run(debug=True)