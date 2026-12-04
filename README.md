# Advanced Backend Development — Assignment 3

Two Django apps implement the assignment questions independently:

- `question_01_blog`: blog URL converters and views that print captured URL values.
- `question_02_bookstore`: database-backed book listing, detail, update, and delete views.

## Run with uv

```bash
uv sync
uv run python manage.py migrate
uv run python manage.py runserver
```

The blog routes are available under `/blog/`. Book routes are available under
`/books/` and `/book/<id>/`. Use `/admin/` to add sample books after creating a
superuser with `uv run python manage.py createsuperuser`.

Run the tests with `uv run python manage.py test`.
