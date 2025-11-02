My Folder Structure

myproject/
├── myproject/
│   ├── __init__.py
│   ├── celery.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── eventapp/
│   ├── migrations/
│   ├── models.py
│   ├── views.py
│   ├── tasks.py
│   ├── urls.py
│   └── templates/
│       ├── register.html
│       ├── login.html
│       ├── event_list.html
│       ├── event_detail.html
│       └── review_form.html
├── manage.py
└── requirements.txt


First Step:

Register a user using url: register/

and then it will give register user and give access and refresh token that will be in headers in authorization Bearer


In this i have added a extra field role:user/organizer


A user cannot access urls without login use login/ url for that and access token in headers

if a person is organizer then only he can create,update,delete events

A user cannot create rsvp for same event more than once



A user cannot create review for same event more than once



---Additionally i have also tried to use celery 


