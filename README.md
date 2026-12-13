# Bwar3amino
 a cool multiplate and  free project  with cool Facilitates  to share your blogs on it 

 # About commits
I'm trying to explain all the changes in my commit messages, but sometimes I don't make any special changes. Instead, I just make some minor edits and commit with messages like 'ss' or some random and unprofessional info.

 # How to run

```
pip install -r requirements.txt
cp .env.example .env
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Tests: `DJANGO_DEBUG=1 python manage.py test`


# On the real host
also you can visit Bwar3amino on real host :
https://barsam.pythonanywhere.com/




## Styles

The built CSS is committed. After changing classes in templates:

```
npx @tailwindcss/cli@4 -i assets/app.css -o static/css/app.css --minify
```
(needs Node.js, after `npm install tailwindcss@4 @tailwindcss/cli@4`)
