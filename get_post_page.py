import requests

page_id = "738184626043848"
access_token = "EAAlHulPMUJsBPKZAtqGJoNMtsMSGAkOUYTUf5dNPdZCJZCl1ZAdZCtLa4aotA4mvAPqa8dweoRNWXDsazE28BkF57xNxc7i0l2x1Qa24SfHluZCerURY5fMocSIM65CZAXfWceKefqPRatU2Ok4ZBZB4nFBWlQcOfwGZC8nZBbGbvjcs0SLdyJlO7mryUOD1Wzem1RFzZA8LgRDCAINJos0F0HT1WglmRK9wVjehwNHpbb8ZD"

url = f"https://graph.facebook.com/v18.0/{page_id}/posts"
params = {
    "fields": "id,message,created_time,permalink_url,full_picture",
    "limit": 10,  # bạn có thể chỉnh số lượng post trả về tại đây
    "access_token": access_token
}

res = requests.get(url, params=params)

if res.status_code == 200:
    posts = res.json().get("data", [])
    print("📄 Danh sách bài viết:")
    for post in posts:
        print("-" * 40)
        print(f"🆔 ID: {post.get('id')}")
        print(f"📅 Ngày đăng: {post.get('created_time')}")
        print(f"✏️ Nội dung: {post.get('message', '(không có nội dung)')}")
        print(f"🔗 Link bài viết: {post.get('permalink_url')}")
        print(f"🖼️ Hình ảnh: {post.get('full_picture')}")
else:
    print("❌ Lỗi khi lấy bài viết:", res.text)
