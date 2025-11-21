import requests
import json
import os
from datetime import datetime, timedelta

DATA_FILE = 'news_data.json'
API_URL = "https://admin.hkgamestar.com/api/article/list?locale=hk&catid=0&page=1"

def load_saved_news():
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, 'r', encoding='utf-8') as f:
                return json.load(f)
        except:
            return []
    return []

def save_news(news_items):
    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump(news_items, f, ensure_ascii=False, indent=4)

def fetch_news(page=1):
    try:
        url = f"{API_URL.split('&page=')[0]}&page={page}"
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
            'Origin': 'https://domo.hkgamestar.com',
            'Referer': 'https://domo.hkgamestar.com/'
        }
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        data = response.json()
        
        # The API returns data in data.data
        if 'data' in data and 'data' in data['data']:
            return data['data']['data']
        return []
    except Exception as e:
        print(f"Error fetching news page {page}: {e}")
        return None

def fetch_news_by_date_range(days):
    all_news = []
    page = 1
    max_pages = 10 # Safety limit
    cutoff_date = datetime.now() - timedelta(days=days)
    
    print(f"Fetching news since {cutoff_date}")

    while page <= max_pages:
        news_items = fetch_news(page)
        if not news_items:
            break
            
        # Check dates
        page_has_valid_items = False
        for item in news_items:
            # Parse date: "2024-07-03 13:53:28"
            try:
                item_date = datetime.strptime(item['created_at'], "%Y-%m-%d %H:%M:%S")
                if item_date >= cutoff_date:
                    all_news.append(item)
                    page_has_valid_items = True
            except ValueError:
                continue
        
        # If the last item on this page is older than cutoff, we can stop (assuming sorted desc)
        # But to be safe, if NO items on this page were valid, we definitely stop.
        # If SOME were valid, the next page might have more (if mixed? unlikely for news).
        # Let's assume strict reverse chronological order.
        if not page_has_valid_items:
            break
            
        # Optimization: if the last item is already older, stop.
        try:
            last_item_date = datetime.strptime(news_items[-1]['created_at'], "%Y-%m-%d %H:%M:%S")
            if last_item_date < cutoff_date:
                break
        except:
            pass

        page += 1
    
    # Update storage with what we found (merging? or just replacing?)
    # The user request implies "I want to see X", so maybe just return it for display?
    # But the app structure relies on the file. Let's update the file with these items 
    # merged with existing, or just overwrite if we consider this a "refresh all"
    # Let's merge to keep history if we have it? 
    # Actually, for simplicity and consistency with "monitor", let's just save what we found 
    # if it's a "fetch history" operation, or maybe we shouldn't overwrite the "monitor" state?
    # The user asked for a feature to "grab" info. 
    # Let's save it so the index page shows it.
    save_news(all_news)
    return all_news

def check_for_updates():
    current_news = fetch_news()
    if current_news is None:
        return {"status": "error", "message": "Failed to fetch news"}

    saved_news = load_saved_news()
    saved_ids = {item['id'] for item in saved_news}
    
    new_items = []
    for item in current_news:
        if item['id'] not in saved_ids:
            item['is_new'] = True
            new_items.append(item)
    
    # If we have new items, update the saved file
    # We want to keep the full list, but maybe mark new ones or just save the latest state
    # For simplicity, let's save the current full list as the new state
    if new_items:
        save_news(current_news)
        return {"status": "updated", "new_count": len(new_items), "news": current_news, "new_items": new_items}
    
    # Even if no new items, we might want to update the saved list to ensure it's fresh (e.g. if items were removed)
    # But primarily we care about new stuff.
    if not saved_news:
        # First run
        save_news(current_news)
        return {"status": "initialized", "news": current_news}

    return {"status": "no_change", "news": saved_news}

def get_stored_news():
    return load_saved_news()
