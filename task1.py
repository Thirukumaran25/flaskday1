from flask import Flask

app = Flask(__name__)


@app.route('/')
def home():
    return '''
    <h1>Jack</h1>
    <p>Software Developer</p>
    <p>Email: Jack@example.com</p>
    <p>Phone: +1 234 567 8900</p>
    '''


@app.route('/about')
def about():
    return '''
    <h2>About Me</h2>
    <p>I am a passionate software developer with 5 years of experience in Python, Flask, and web technologies.</p>
    '''


@app.route('/skills/<name>')
def skills(name):
    people_skills = {
        'john': ['Python', 'Flask', 'HTML', 'JavaScript'],
        'jane': ['Java', 'Spring', 'MySQL'],
        'alice': ['C++', 'AI/ML', 'Data Science']
    }

    skills_list = people_skills.get(name.lower())

    if skills_list:
        skills_html = '<ul>' + ''.join(f'<li>{skill}</li>' for skill in skills_list) + '</ul>'
        return f'<h2>Skills for {name.capitalize()}</h2>{skills_html}'
    else:
        return f'<h2>No skills found for {name.capitalize()}</h2>', 404

if __name__ == '__main__':
    app.run(debug=True)
