# Import
from flask import Flask, render_template,request, redirect



app = Flask(__name__)

# Página de contenidos en ejecución
@app.route('/')
def index():
    return render_template('index.html')


# Habilidades dinámicas
@app.route('/', methods=['POST'])
def process_form():
    button_python = request.form.get('button_python')
    button_discord = request.form.get('button_discord')
    button_HTML = request.form.get('button_HTML')
    button_db = request.form.get('button_db')
    email = request.form.get('email')
    text = request.form.get('text_area')
    with open('contact_form.txt', 'a', encoding='utf'-8) as f:
        f.write(f"Email: {email}\n")
        f.write(f"Text: {text}\n")
        f.write('----------------------\n')
       
        


    return render_template('index.html', button_python=button_python
                           , button_discord=button_discord
                           , button_HTML=button_HTML
                           , button_db=button_db
                           , email=email
                           , text=text
                           )






if __name__ == "__main__":
    app.run(debug=True)
