# Django-Books-Project
Django eBook web application for COMP-8347 Internet Applications, built through weekly labs with models, forms, authentication, sessions, and admin customization.
# mysiteF25 – Django eBook Website (COMP-8347)

This repository contains **mysiteF25**, a Django project developed for the **Internet Applications & Distributed Systems** course at the University of Windsor.

The main app, `books`, is an eBook / library-style website built step by step through weekly labs. Over the labs, the project evolves from simple views and templates into a small but complete web application with models, forms, authentication, cookies, and sessions.

## Features

- **Book catalog**
  - List and detail pages for books
  - Basic navigation between home, about, and book details

- **Data models**
  - `Book`, `Publisher`, `Member`, `Order`, and `Review` models (lab-dependent)
  - Relationships between members, their orders, and borrowed / reviewed books

- **Forms & user interaction**
  - HTML forms to place orders and capture user choices
  - Server-side validation and confirmation pages
  - Basic feedback / preference forms in the UI

- **User accounts & membership**
  - Uses Django’s built-in `User` model
  - `Member` model extending `User` to store extra profile information
  - Customized Django admin to edit `Member` info inline on the User page

- **Authentication**
  - Custom login and logout views using Django’s authentication framework
  - Access-controlled views that require a logged-in user
  - “Check reviews” view that only allows registered members to see average ratings

- **Cookies & sessions**
  - Cookie-based “lucky number” displayed on the About page
  - Session-based tracking of `last_login` with a one-hour expiry
  - Index page showing the user’s last login time (or a message if it has expired)

## Tech Stack

- Python 3
- Django 5.x
- SQLite (default Django dev database)
- HTML templates with Django template language
- Basic CSS for layout and styling

## Project Purpose

This project is mainly for learning and practicing:

- Django models, ORM, and relationships  
- URL routing and view functions  
- Templates, template inheritance, and context  
- Forms, validation, and POST handling  
- Authentication & authorization with Django’s auth system  
- Working with cookies and the session framework  
- Customizing the Django admin site

Because it’s a lab-based project, you’ll see the code organized and extended incrementally over multiple weeks rather than as a single “from scratch” app.
