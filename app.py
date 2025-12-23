from fileinput import filename
import pandas as pd
from flask import Flask, session, request, render_template, redirect, url_for
import os
from werkzeug.utils import secure_filename

UPLOAD_FOLDER = os.path.join('staticFiles', 'uploads')

os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# Define allowed files
ALLOWED_EXTENSIONS = {'csv'}

app = Flask(__name__)

# Configure upload file path flask
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

app.secret_key = 'This is your secret key to utilize session in Flask'


def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENTIONS

@app.route('/', methods=['GET', 'POST'])
def index():
    return render_template('index.html')

@app.route('/uploadFile', methods=['GET', 'POST'])
def uploadFile():
    if request.method == 'POST':

        if 'file' not in request.files:
            return render_template('index.html', error='No file part')

      # upload file flask
        f = request.files.get('file')

        # Extracting uploaded file name
        if f:
            filename = secure_filename(f.filename)
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)

            f. save(filepath)

            session['uploaded_data_file_path'] = os.path.join(app.config['UPLOAD_FOLDER'], filename)

        return redirect(url_for('showData'))
    return render_template("index2.html")


@app.route('/show_data')
def showData():
    # Uploaded File Path
    data_file_path = session.get('uploaded_data_file_path', None)

    if not data_file_path or not os.path.exists(data_file_path):
        return redirect(url_for('uploadFile'))
    
    try:
    # read csv
        uploaded_df = pd.read_csv(data_file_path, encoding='unicode_escape')
    # Converting to html Table
        uploaded_df_html = uploaded_df.to_html()
        return render_template('show_csv_data.html', data_var=uploaded_df_html)
    except Exception as e:
        return render_template('index.html', error='No file part')


if __name__ == '__main__':
    app.run(debug=True)