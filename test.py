

import requests

def get_posts(page_id, access_token):
    url = f"https://graph.facebook.com/v18.0/{page_id}/posts?access_token={access_token}"
    res = requests.get(url)
    print(res)
    # if res.status_code == 200:
    #     return [p.get('message', 'No message') for p in res.json().get('data', [])]
    # return {"error": res.text}


if __name__ == '__main__':
    token = 'EAAlHulPMUJsBPKZAtqGJoNMtsMSGAkOUYTUf5dNPdZCJZCl1ZAdZCtLa4aotA4mvAPqa8dweoRNWXDsazE28BkF57xNxc7i0l2x1Qa24SfHluZCerURY5fMocSIM65CZAXfWceKefqPRatU2Ok4ZBZB4nFBWlQcOfwGZC8nZBbGbvjcs0SLdyJlO7mryUOD1Wzem1RFzZA8LgRDCAINJos0F0HT1WglmRK9wVjehwNHpbb8ZD'
    get_posts(61578248307165, token)



# build
# pip install pyinstaller
# pyinstaller --onefile main.py
