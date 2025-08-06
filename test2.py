import requests

page_id = "738184626043848"
# page_id = "61578248307165"

access_token = "EAAlHulPMUJsBPKZAtqGJoNMtsMSGAkOUYTUf5dNPdZCJZCl1ZAdZCtLa4aotA4mvAPqa8dweoRNWXDsazE28BkF57xNxc7i0l2x1Qa24SfHluZCerURY5fMocSIM65CZAXfWceKefqPRatU2Ok4ZBZB4nFBWlQcOfwGZC8nZBbGbvjcs0SLdyJlO7mryUOD1Wzem1RFzZA8LgRDCAINJos0F0HT1WglmRK9wVjehwNHpbb8ZD"

url = f"https://graph.facebook.com/v18.0/{page_id}"
params = {
    "fields": "id,name,about,fan_count,link,location,phone,website,category,emails,description",
    "access_token": access_token
}

res = requests.get(url, params=params)
if res.status_code == 200:
    print("📘 Thông tin Fanpage:")
    print(res.json())
else:
    print("❌ Lỗi khi gọi API:", res.text)
