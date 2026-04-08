from flask import Flask, render_template, request, jsonify
import json
import os
from datetime import datetime

app = Flask(__name__)

# 数据文件路径
DATA_FILE = os.path.join(os.path.dirname(__file__), 'data', 'articles.json')


def read_articles():
    """从 JSON 文件读取所有文章"""
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, 'r', encoding='utf-8') as f:
        return json.load(f)


def write_articles(articles):
    """将文章列表写入 JSON 文件"""
    os.makedirs(os.path.dirname(DATA_FILE), exist_ok=True)
    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump(articles, f, ensure_ascii=False, indent=2)


@app.route('/')
def index():
    """首页：显示所有文章，按日期倒序"""
    articles = read_articles()
    articles.sort(key=lambda x: x['date'], reverse=True)
    return render_template('index.html', articles=articles)


@app.route('/article/<int:article_id>')
def article(article_id):
    """文章详情页"""
    articles = read_articles()
    art = next((a for a in articles if a['id'] == article_id), None)
    if not art:
        return render_template('404.html'), 404
    return render_template('article.html', article=art)


@app.route('/about')
def about():
    """关于我页面"""
    return render_template('about.html')


@app.route('/admin')
def admin():
    """后台：添加文章页面"""
    return render_template('admin.html')


@app.route('/api/add_article', methods=['POST'])
def add_article():
    """API：接收 JSON 数据并保存新文章"""
    data = request.get_json()
    if not data or not data.get('title') or not data.get('content'):
        return jsonify({'success': False, 'error': '标题和内容不能为空'}), 400

    articles = read_articles()
    new_id = max((a['id'] for a in articles), default=0) + 1

    new_article = {
        'id': new_id,
        'title': data['title'].strip(),
        'date': datetime.now().strftime('%Y-%m-%d'),
        'content': data['content'],
        'tags': data.get('tags', []),
        'summary': data.get('summary', '').strip()
    }

    articles.append(new_article)
    write_articles(articles)

    return jsonify({'success': True, 'id': new_id})


if __name__ == '__main__':
    # debug=True 时修改代码会自动重载，生产环境请关闭
    app.run(debug=True, port=5000)
