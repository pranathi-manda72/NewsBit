from flask import Flask, render_template, request
import requests

app = Flask(__name__)

# 🔑 Replace this with your NewsAPI key
API_KEY = "968b4f0ed5a6456e932700a92c57b175"

# Function to fetch news
def get_news(query=None, category=None):
    url = "https://newsapi.org/v2/top-headlines"
    params = {"apiKey": API_KEY, "language": "en"}

    if query:
        url = "https://newsapi.org/v2/everything"
        params["q"] = query
    elif category:
        params["category"] = category.lower()

    response = requests.get(url, params=params)
    data = response.json()

    articles = []
    if data.get("articles"):
        for article in data["articles"][:5]:  # only show top 5
            articles.append({
                "title": article["title"],
                "description": article.get("description", "No summary available"),
                "url": article["url"]
            })
    return articles


@app.route('/')
def login():
    return render_template('login.html')


@app.route('/do_login', methods=['POST'])
def do_login():
    return render_template('home.html', articles=[])


@app.route('/home', methods=['GET', 'POST'])
def home():
    query = request.args.get("q")
    category = request.args.get("category")

    articles = get_news(query=query, category=category)
    return render_template('home.html', articles=articles)


if __name__ == '__main__':
    app.run(debug=True)
