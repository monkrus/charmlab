from fastapi import APIRouter, Query

router = APIRouter()

@router.get("/report")
def get_expense_report(user_id: str = Query(...)):
    return {"user_id": user_id, "total_expenses": 4200, "status": "report generated"}

@router.get("/all-pending")
def get_all_pending():
    return {"pending_expenses": [
        {"id": 1, "amount": 120, "status": "pending"},
        {"id": 2, "amount": 75, "status": "pending"}
    ]}
