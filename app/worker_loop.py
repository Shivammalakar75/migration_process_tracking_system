from app.tasks import fill_email_task
import time

def run_full_migration():
    while True:
        result = fill_email_task.delay()
        updated = result.get()

        if updated == 0:
            print("Migration complete")
            break

        time.sleep(10)