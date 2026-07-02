from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

orders_db = [
    {"id": 1, "customer_name": "Nguyen Van A", "status": "PENDING"},
    {"id": 2, "customer_name": "Tran Thi B", "status": "SHIPPING"}
]

# Model nhận dữ liệu
class StatusUpdate(BaseModel):
    status: str


@app.get("/orders/{order_id}")
def get_order(order_id: int):
    order = next((o for o in orders_db if o["id"] == order_id), None)

    if not order:
        raise HTTPException(
            status_code=404,
            detail="Order not found"
        )

    return order


@app.put("/orders/{order_id}/status")
def update_order_status(order_id: int, data: StatusUpdate):
    # Kiểm tra đơn hàng có tồn tại không
    order = next((o for o in orders_db if o["id"] == order_id), None)

    if not order:
        raise HTTPException(
            status_code=404,
            detail="Order not found"
        )

    # Kiểm tra trạng thái hợp lệ
    valid_status = ["PENDING", "SHIPPING", "DELIVERED"]

    if data.status not in valid_status:
        raise HTTPException(
            status_code=400,
            detail="Trạng thái không hợp lệ"
        )

    # Cập nhật trạng thái
    order["status"] = data.status

    return {
        "statusCode": 200,
        "message": "Cập nhật thành công",
        "data": order
    }