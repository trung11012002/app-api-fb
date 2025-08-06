
import tkinter as tk
from tkinter import messagebox
from fb_api import get_posts, get_comments, get_reactions, get_info_manager_page

def start_gui():
    def handle_get_posts():
        page_id = entry_id.get()
        token = entry_token.get()
        data = get_posts(page_id, token)
        show_result(data)

    def handle_get_comments():
        post_id = entry_id.get()
        token = entry_token.get()
        data = get_comments(post_id, token)
        show_result(data)

    def handle_get_reactions():
        post_id = entry_id.get()
        token = entry_token.get()
        data = get_reactions(post_id, token)
        show_result(data)

    def handle_get_info_page_manager():
        # post_id = entry_id.get()
        token = entry_token.get()
        data = get_info_manager_page(token)
        show_result(data)

    def show_result(data):
        output.delete("1.0", tk.END)
        if isinstance(data, list):
            for idx, item in enumerate(data, start=1):
                # Lấy các giá trị từ item
                item_id = item.get("id", "N/A")
                name = item.get("name", "N/A")
                category = item.get("category", "N/A")
                token = item.get("access_token", "N/A")

                # Format kết quả rõ ràng
                output_formatted = (
                    f"{idx}. 🆔 ID: {item_id}\n"
                    f"   📛 Name: {name}\n"
                    f"   📂 Category: {category}\n"
                    f"   🔐 Access Token: {token[:40]}...\n\n"  # chỉ hiện 40 ký tự đầu token
                )

                output.insert(tk.END, output_formatted)
        else:
            output.insert(tk.END, str(data))


    root = tk.Tk()
    root.title("Facebook API Grabber")

    tk.Label(root, text="Page/Post ID:").pack()
    entry_id = tk.Entry(root, width=50)
    entry_id.pack()

    tk.Label(root, text="Access Token:").pack()
    entry_token = tk.Entry(root, width=50, show="*")
    entry_token.pack()    

    # lấy thông tin trang đang quản lý

    tk.Button(root, text="Get Posts", command=handle_get_posts).pack(pady=5)
    tk.Button(root, text="Get Comments", command=handle_get_comments).pack(pady=5)
    tk.Button(root, text="Get Reactions", command=handle_get_reactions).pack(pady=5)
    tk.Button(root, text="Get Page Manager Info", command=handle_get_info_page_manager).pack(pady=5)

    output = tk.Text(root, width=80, height=20)
    output.pack()

    root.mainloop()
