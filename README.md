# SmartShop - Django Ecommerce Project

This is a beginner-friendly responsive ecommerce website using Django, Python, HTML, CSS, JavaScript, and SQLite SQL database.

## Features
- Responsive homepage
- Product category list
- Product search bar
- Product detail page
- Product gallery photos
- Add to cart using Django session
- Admin panel for adding categories, products, stock, price, main image, and gallery images
- SQLite database included by Django after migration

## How to run

```bash
cd django_ecommerce_project
python -m venv env
# Windows
.env\Scripts\activate
# If the above does not work, use:
env\Scripts\activate

pip install -r requirements.txt
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Open website:
```text
http://127.0.0.1:8000/
```

Open admin panel:
```text
http://127.0.0.1:8000/admin/
```

## Admin steps
1. Login to admin panel.
2. Add Category.
3. Add Product with name, price, stock, description, category, and main image.
4. In product page admin, add gallery images in the Product gallery section.
5. Save and open the homepage.

## Notes
- SQLite database file `db.sqlite3` will be created after running migrate.
- Uploaded images will be stored inside the `media/` folder.
