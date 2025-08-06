
import requests

def get_posts(page_id, access_token):
    url = f"https://graph.facebook.com/v18.0/{page_id}/posts?access_token={access_token}"
    res = requests.get(url)
    if res.status_code == 200:
        return [p.get('message', 'No message') for p in res.json().get('data', [])]
    return {"error": res.text}

def get_comments(post_id, access_token):
    url = f"https://graph.facebook.com/v18.0/{post_id}/comments?access_token={access_token}"
    res = requests.get(url)
    if res.status_code == 200:
        return [c.get('message', 'No comment') for c in res.json().get('data', [])]
    return {"error": res.text}

def get_reactions(post_id, access_token):
    url = f"https://graph.facebook.com/v18.0/{post_id}/reactions?access_token={access_token}"
    res = requests.get(url)
    if res.status_code == 200:
        return [r.get('type', 'Unknown') for r in res.json().get('data', [])]
    return {"error": res.text}

def get_info_manager_page(access_token):
    url = f"https://graph.facebook.com/v19.0/me/accounts?access_token={access_token}"
    res = requests.get(url)
    print(res)
    if res.status_code == 200:
        result = [r.get('type', 'Unknown') for r in res.json().get('data', [])]
        result = res.json().get('data', [])
        res = []
        for item in result:
            print(item)
            obj = {
                "id": item.get('id'),
                "name": item.get('name'),
                "category": item.get('category'),
                "access_token": item.get('access_token')
            }
            print(obj)
            res.append(obj)
        # print(result)
        return result
    return {"error": res.text}