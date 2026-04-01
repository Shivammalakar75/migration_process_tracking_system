from sqlalchemy import text
# from sqlalchemy.orm import Session
# from fastapi import Depends
from app import db
from app.db import engine
from app.deps import get_db
from app.celery_app import celery_app


@celery_app.task(bind=True, autoretry_for=(Exception,), retry_backoff=5, retry_kwargs={"max_retries": 3})
def fill_email_task(self):
    with engine.connect() as conn:

        # total count
        total = conn.execute(text("SELECT COUNT(*) FROM students")).scalar()

        # update batch
        result = conn.execute(text("""
            UPDATE students
            SET email = CONCAT(LOWER(REPLACE(full_name, ' ', '')), '1111@gmail.com')
            WHERE email IS NOT NULL
            LIMIT 1000
        """))
        conn.commit()

        updated = result.rowcount

        # update tracking table
        conn.execute(text("""
        INSERT INTO migration_status (task_name, processed, total, status)
        VALUES ('email_migration', :processed, :total, 'running')
        ON DUPLICATE KEY UPDATE
            processed = processed + VALUES(processed),
            total = VALUES(total),
            status = 'running'
        """), {
            "processed": updated,
            "total": total
        })
        conn.commit()

        return updated