from flask import Flask, send_from_directory
import os

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

@app.route('/')
def index():
    """Serve trang chính giftcode."""
    return send_from_directory(BASE_DIR, 'lienquan_giftcode.html')

@app.route('/<path:filename>')
def serve_static(filename):
    """Serve các file tĩnh (ảnh, css, ...) từ cùng thư mục."""
    return send_from_directory(BASE_DIR, filename)

if __name__ == '__main__':
    print("=" * 50)
    print("  Liên Quân Giftcode Server")
    print("=" * 50)
    print("  Local  : http://127.0.0.1:5004")
    print("  Network: http://192.168.1.9:5004")
    print("=" * 50)
    # host='0.0.0.0' → lắng nghe trên tất cả interface
    # → truy cập được qua 127.0.0.1 và 192.168.1.9
    app.run(host='0.0.0.0', port=5004, debug=False)
