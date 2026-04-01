
from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from app.deps import get_db
from app.models import MigrationStatus, Student
from app.tasks import fill_email_task

app = FastAPI()

@app.get("/")
def root():
    return {"message": "API is working!"}

@app.get("/students")
def get_students(db: Session = Depends(get_db)):
    students = db.query(Student).all()
    if not students:
        raise HTTPException(status_code=404, detail="No students found")
    return {"status":"200 ok", "data": students}

@app.post("/start-email-migration")
def start_migration():
    fill_email_task.delay()
    return {"msg": "Email migration started"}



# @app.get("/migration-status")
# def migration_status():
#     with engine.connect() as conn:
#         result = conn.execute(text("""
#             SELECT SUM(processed) as done, MAX(total) as total
#             FROM migration_tracking
#             WHERE task_name = 'email_migration'
#         """)).mappings().first()

#         return {
#             "processed": result["done"] or 0,
#             "total": result["total"] or 0
#         }

@app.get("/migration-status")
def migration_status(db: Session = Depends(get_db)):
    status = db.query(MigrationStatus).filter(MigrationStatus.task_name == 'email_migration').first()
    if not status:
        return {"processed": 0, "total": 0, "status": "not started"}
    return {
        "processed": status.processed,
        "total": status.total,
        "status": status.status
    }