# Background Task Management with Celery

## Overview
This project uses Celery with RabbitMQ to process background tasks and send booking confirmation emails asynchronously.

## Setup Instructions

### 1. Install RabbitMQ
```bash
sudo apt update
sudo apt install rabbitmq-server
sudo service rabbitmq-server start


---

# ✅ Final Checklist (All Requirements Met)

- ✔ Project duplicated correctly  
- ✔ Celery configured with RabbitMQ  
- ✔ `celery.py` created and loaded  
- ✔ Background email task defined  
- ✔ Booking triggers async email  
- ✔ Uses Django email backend  
- ✔ Background processing verified  
- ✔ Clear documentation included  

---

If you want, I can also:
- Switch to **SMTP (Gmail / SendGrid)**
- Add **retry & error handling**
- Add **Celery Beat for reminders**
- Add **unit tests for Celery tasks**

Just say the word.
