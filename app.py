from flask import Flask, request, render_template_string, jsonify
from ml_engine import train_model, predict_category
from expert_system import generate_solution
from prompt_engineering import build_prompt

app = Flask(__name__)

model, vectorizer = train_model()

HTML = """
<!DOCTYPE html>
<html>
<head>
<title>Advanced ML Expert Guidance</title>
<style>
body{
font-family:Arial;
background:#f4f6f9;
padding:30px;
}
.container{
max-width:1100px;
margin:auto;
}
textarea{
width:100%;
height:140px;
padding:15px;
font-size:16px;
}
button{
background:#0070f3;
color:white;
border:none;
padding:12px 24px;
margin-top:15px;
cursor:pointer;
font-size:16px;
}
.card{
background:white;
padding:25px;
margin-top:25px;
border-radius:10px;
box-shadow:0 2px 10px rgba(0,0,0,0.1);
}
pre{
white-space:pre-wrap;
}
</style>
</head>
<body>
<div class="container">
<h1>🧠 Advanced Machine Learning Expert Guidance System</h1>
<p>Ask any technical, career, business, AI, programming, or deployment question.</p>

<form method="POST">
<textarea name="question" placeholder="Enter your question here..."></textarea>
<br>
<button type="submit">Generate Expert Guidance</button>
</form>

{% if result %}
<div class="card">
<h2>Predicted Domain</h2>
<p>{{result.category}}</p>

<h2>Prompt Engineering Construction</h2>
<pre>{{result.prompt}}</pre>

<h2>Detailed Solution</h2>
<pre>{{result.solution}}</pre>

<h2>Recommended References</h2>
<ul>
{% for item in result.references %}
<li><a href="{{item}}" target="_blank">{{item}}</a></li>
{% endfor %}
</ul>

<h2>Recommended Tools & Technologies</h2>
<ul>
{% for tool in result.tools %}
<li>{{tool}}</li>
{% endfor %}
</ul>

<h2>Best Practices</h2>
<ul>
{% for item in result.best_practices %}
<li>{{item}}</li>
{% endfor %}
</ul>

<h2>Common Mistakes to Avoid</h2>
<ul>
{% for item in result.mistakes %}
<li>{{item}}</li>
{% endfor %}
</ul>

</div>
{% endif %}
</div>
</body>
</html>
"""

@app.route("/", methods=["GET","POST"])
def home():
    result = None

    if request.method == "POST":
        question = request.form.get("question","")

        if question.strip():
            category = predict_category(question, model, vectorizer)
            prompt = build_prompt(question, category)

            expert = generate_solution(category, question)

            result = {
                "category": category,
                "prompt": prompt,
                "solution": expert["solution"],
                "references": expert["references"],
                "tools": expert["tools"],
                "best_practices": expert["best_practices"],
                "mistakes": expert["mistakes"]
            }

    return render_template_string(HTML, result=result)

@app.route("/api", methods=["POST"])
def api():
    data = request.json
    question = data.get("question","")

    category = predict_category(question, model, vectorizer)
    prompt = build_prompt(question, category)
    expert = generate_solution(category, question)

    return jsonify({
        "category": category,
        "prompt": prompt,
        "expert_guidance": expert
    })

application = app
handler = app

if __name__ == "__main__":
    app.run(debug=True)