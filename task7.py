from flask import Flask

app = Flask(__name__)


profiles = {
    "alex": {
        "name": "Alex Johnson",
        "title": "Full Stack Developer",
        "email": "alex@example.com",
        "skills": ["Python", "Flask", "React", "SQL"],
        "projects": [
            {"title": "Portfolio Website", "tech": "HTML, CSS, Flask"},
            {"title": "Task Manager App", "tech": "React, Flask, PostgreSQL"}
        ]
    },
    "maya": {
        "name": "Maya Lee",
        "title": "Data Analyst",
        "email": "maya@example.com",
        "skills": ["Python", "Pandas", "Excel", "Power BI"],
        "projects": [
            {"title": "Sales Dashboard", "tech": "Power BI, Excel"},
            {"title": "Data Cleaning Script", "tech": "Python, Pandas"}
        ]
    }
}

@app.route('/portfolio/<name>')
def portfolio(name):
    user = profiles.get(name.lower())
    if not user:
        return f"<h2>User '{name}' not found.</h2>", 404

    return f"""
    <h1>{user['name']}</h1>
    <p><b>Title:</b> {user['title']}</p>
    <p><b>Email:</b> {user['email']}</p>
    <p><a href="/portfolio/{name}/skills">Skills</a> | 
       <a href="/portfolio/{name}/projects">Projects</a></p>
    <hr>
    """

@app.route('/portfolio/<name>/skills')
def skills(name):
    user = profiles.get(name.lower())
    if not user:
        return f"<h2>User '{name}' not found.</h2>", 404

    skills_html = ''.join(f"<li>{skill}</li>" for skill in user['skills'])

    return f"""
    <h2>{user['name']}'s Skills</h2>
    <ul>{skills_html}</ul>
    <p><a href="/portfolio/{name}">Back to Profile</a></p>
    """

@app.route('/portfolio/<name>/projects')
def projects(name):
    user = profiles.get(name.lower())
    if not user:
        return f"<h2>User '{name}' not found.</h2>", 404

    rows = ''.join(f"<tr><td>{p['title']}</td><td>{p['tech']}</td></tr>" for p in user['projects'])

    return f"""
    <h2>{user['name']}'s Projects</h2>
    <table border="1" cellpadding="5" cellspacing="0">
        <tr><th>Project</th><th>Technologies</th></tr>
        {rows}
    </table>
    <p><a href="/portfolio/{name}">Back to Profile</a></p>
    """

if __name__ == '__main__':
    app.run(debug=True)
