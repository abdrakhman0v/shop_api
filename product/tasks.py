from celery import shared_task

@shared_task
def func():
    print('hello world')