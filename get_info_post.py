import requests

# Thay bằng access_token hợp lệ (token người dùng, không phải token trang)
access_token = 'EAAlHulPMUJsBPBAsPKPFZAwHtzlBxZBCJyW3PMudmZCbNZAZBGLBekJYb8ewYUTPy3w1XclksPHfXy1338bHhYlLYt2OUigfG5Shz7U3mZCoZAbpB456UJtcmSu5b2l79ZCoaGip7NqDhk6pCFQ6wu8KBIeEEL513otQnZBnvJHrRjgUsjJRvMQ7ZAhptJNDh3uu5kioE6HNrFY1TuBCfn0APukNODsxgFDnQeRDQU'
user_id = '100070216172983'  # hoặc ID người dùng cụ thể

# Tạo URL API để lấy danh sách bài viết từ trang cá nhân
url = f'https://graph.facebook.com/v19.0/{user_id}/posts?access_token={access_token}'

# Gửi yêu cầu GET đến Facebook Graph API
response = requests.get(url)

# Kiểm tra phản hồi
if response.status_code == 200:
    data = response.json()

    # Kiểm tra nếu có dữ liệu bài viết
    if 'data' in data:
        for post in data['data']:
            post_id = post.get('id')
            message = post.get('message', '[Không có nội dung]')
            print(f'Post ID: {post_id}')
            print(f'Message: {message}')
            print('-' * 50)
    else:
        print("Không tìm thấy bài viết nào.")
else:
    print(f"Lỗi: {response.status_code}")
