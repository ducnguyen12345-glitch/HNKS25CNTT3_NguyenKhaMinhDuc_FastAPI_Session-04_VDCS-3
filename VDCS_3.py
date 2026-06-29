# 1. Input của bài toán
# API nhận 2 Query Parameters:
# keyword: str 
# max_price: float 

# 2. Output mong muốn
# Trả về sản phẩm thỏa mãn điều kiện tìm kiếm.
# Nếu:Không truyền gì -> trả về toàn bộ sản phẩm.
# Có keyword -> trả về sản phẩm có tên chứa từ khóa.
# Có max_price -> trả về sản phẩm có giá nhỏ hơn hoặc bằng giá truyền vào.
# Có cả hai -> trả về sản phẩm thỏa cả hai điều kiện.

# Nếu max_price < 0 => {"detail": "max_price không được âm"}

# 3. Đề xuất giải pháp
# Kiểm tra max_price.
# Nếu âm → trả lỗi.
# Duyệt danh sách sản phẩm.
# Kiểm tra điều kiện keyword.
# Kiểm tra điều kiện max_price.
# Thỏa cả hai thì thêm vào danh sách kết quả.
# Trả kết quả.

# 4. Thiết kế các bước xử lý
# Nhận keyword, max_price

# Kiểm tra max_price

# Nếu max_price < 0

# Trả lỗi

# Duyệt products

# Kiểm tra keyword

# Kiểm tra max_price

# Thỏa mãn

# Thêm vào result

# Trả result

from fastapi import FastAPI

app = FastAPI()
products = [
    {"id": 1, "name": "Laptop", "price": 15000000},
    {"id": 2, "name": "Mouse", "price": 200000},
    {"id": 3, "name": "Keyboard", "price": 500000},
    {"id": 4, "name": "Monitor", "price": 3000000}
]

@app.get('/products')
def get_products(keyword: str = None, max_price: float = None):
    if max_price is not None and max_price < 0:
        return {
            "detail": "max_price không được âm"
        }
    
    result = []
    for p in products:
        if keyword:
            if keyword.lower() not in p['name'].lower():
                continue

        if max_price:
            if p['price'] > max_price:
                continue

        result.append(p)

    return result