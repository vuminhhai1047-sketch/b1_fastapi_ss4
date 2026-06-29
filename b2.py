


# Endpoint hiện tại có path parameter
# Path parameter trong bài này là {status}
# Khi gọi orders/status/pending/ biến status nhận giá trị pending
# API trả về sai dữ liệu là do return orders vì nó đều trả về tất cả giá trị mà ko thông qua điều kiện
# DÒng return orders khiến API bỏ qua giá trị status 

from fastapi import FastAPI
app = FastAPI()
orders = [
    {"id": 1, "customer_name": "Nguyễn Văn An", "total": 250000, "status": "pending"},
    {"id": 2, "customer_name": "Trần Thị Bình", "total": 500000, "status": "paid"},
    {"id": 3, "customer_name": "Lê Văn Cường", "total": 150000, "status": "cancelled"},
    {"id": 4, "customer_name": "Phạm Thị Dung", "total": 320000, "status": "pending"}
]
@app.get("/orders/status/{status}")
def get_orders_by_status(status: str):
    return [order for order in orders if order["status"] == status]



