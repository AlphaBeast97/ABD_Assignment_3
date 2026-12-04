from django.test import TestCase
from django.urls import reverse

from .models import Book


class BookstoreRouteTests(TestCase):
    def setUp(self):
        self.book = Book.objects.create(
            title="Django Basics",
            author="A. Writer",
            isbn="1234567890123",
            price="24.99",
        )

    def test_list_and_detail(self):
        list_response = self.client.get(reverse("bookstore:book_list"))
        detail_response = self.client.get(
            reverse("bookstore:book_detail", kwargs={"book_id": self.book.pk})
        )

        self.assertContains(list_response, "Django Basics")
        self.assertContains(detail_response, "A. Writer")

    def test_update_persists_valid_post(self):
        response = self.client.post(
            reverse("bookstore:book_update", kwargs={"book_id": self.book.pk}),
            {
                "title": "Advanced Django",
                "author": "A. Writer",
                "isbn": "1234567890123",
                "price": "29.50",
                "description": "Updated details",
            },
        )

        self.book.refresh_from_db()
        self.assertRedirects(
            response,
            reverse("bookstore:book_detail", kwargs={"book_id": self.book.pk}),
        )
        self.assertEqual(self.book.title, "Advanced Django")

    def test_delete_requires_post_and_removes_book(self):
        delete_url = reverse("bookstore:book_delete", kwargs={"book_id": self.book.pk})

        confirmation = self.client.get(delete_url)
        self.assertContains(confirmation, "Are you sure")
        self.assertTrue(Book.objects.filter(pk=self.book.pk).exists())

        response = self.client.post(delete_url)
        self.assertRedirects(response, reverse("bookstore:book_list"))
        self.assertFalse(Book.objects.filter(pk=self.book.pk).exists())
