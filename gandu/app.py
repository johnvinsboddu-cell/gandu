from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = "supersecretkey"  # Needed for flashing messages

# Temporary in-memory data storage
celebrities = []


@app.route('/')
def home():
    return render_template('index.html')


@app.route('/admin', methods=['GET', 'POST'])
def admin():
    if request.method == 'POST':
        name = request.form.get('name')
        profession = request.form.get('profession')
        age = request.form.get('age')
        birthdate = request.form.get('birthdate')
        birthplace = request.form.get('birthplace')
        awards = request.form.get('awards')
        bio = request.form.get('bio')
        movies = request.form.get('movies', '')
        image = request.form.get('image', '')

        movies_list = [m.strip() for m in movies.split(',') if m.strip()]

        celebrities.append({
            "name": name,
            "profession": profession,
            "age": age,
            "birthdate": birthdate,
            "birthplace": birthplace,
            "awards": awards,
            "bio": bio,
            "movies": movies_list,
            "image": image
        })

        flash("Celebrity added successfully!")
        return redirect(url_for('admin'))

    return render_template('admin.html', celebrities=celebrities)


@app.route('/user')
def user():
    query = request.args.get("q", "").lower()
    if query:
        filtered = [
            c for c in celebrities
            if query in c["name"].lower() or query in c["profession"].lower()
        ]
    else:
        filtered = celebrities

    return render_template('user.html', celebrities=filtered, search_query=query)


@app.route('/delete/<int:index>', methods=['POST'])
def delete_celebrity(index):
    if 0 <= index < len(celebrities):
        celebrities.pop(index)
        flash("Celebrity deleted successfully!")
    return redirect(url_for('admin'))


if __name__ == '__main__':
    app.run(debug=True)
