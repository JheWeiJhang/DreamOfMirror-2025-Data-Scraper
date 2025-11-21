from flask import Flask, render_template, jsonify, request
import news_monitor
import datetime

import sys
import os

if getattr(sys, 'frozen', False):
    template_folder = os.path.join(sys._MEIPASS, 'templates')
    app = Flask(__name__, template_folder=template_folder)
else:
    app = Flask(__name__)

@app.route('/')
def index():
    news = news_monitor.get_stored_news()
    return render_template('index.html', news=news, last_check=datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"))

@app.route('/check')
def check():
    result = news_monitor.check_for_updates()
    return jsonify(result)

@app.route('/fetch_history')
def fetch_history():
    days = request.args.get('days', default=30, type=int)
    news = news_monitor.fetch_news_by_date_range(days)
    return jsonify({"status": "fetched", "count": len(news), "news": news})

if __name__ == '__main__':
    import webbrowser
    from threading import Timer
    import os

    def open_browser():
        webbrowser.open_new('http://127.0.0.1:5000/')

    # Only open browser if we are in the main process (not the reloader) or if debug is off
    # When debug=True, the reloader spawns a child process. WERKZEUG_RUN_MAIN is set in the child.
    if os.environ.get('WERKZEUG_RUN_MAIN') or not True: # debug is True below
        Timer(1, open_browser).start()

    app.run(debug=True, port=5000)
