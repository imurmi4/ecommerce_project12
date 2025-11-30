# E-Commerce Django Project - Assignment 12

## Description
This project is an e-commerce platform implementing:
- Session management (shopping cart)
- CRUD operations for products, orders, and user profiles
- Admin panel for managing products and orders

## Requirements
- Python 3.x
- Django 5.x (or compatible)
- Pillow (for image uploads)

## Setup Instructions
1. Unzip the project folder.
2. Install dependencies:
   pip install -r requirements.txt
3. Apply migrations:
   python manage.py makemigrations
   python manage.py migrate
4. Create superuser (if needed):
   python manage.py createsuperuser
5. Run the server:
   python manage.py runserver
6. Access the app in browser:
   http://127.0.0.1:8000/

## URLs to Test
- Homepage: /
- Cart: /cart/
- Add to Cart: /cart/add/<product_id>/
- Remove from Cart: /cart/remove/<product_id>/
- Profile: /profile/
- Update Profile: /profile/update/
- Orders: /orders/
- Admin Panel: /admin/
- Admin Product Management: /admin/store/product/add/

## Notes
- Cart uses Django sessions
- Admin can CRUD products and manage orders
- User profiles can be updated and viewed