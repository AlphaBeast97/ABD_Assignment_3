from unittest.mock import patch

from django.test import SimpleTestCase
from django.urls import reverse


class BlogRouteTests(SimpleTestCase):
    def test_blog_root(self):
        response = self.client.get(reverse("blog:post_list"))

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.content, b"All blog posts")

    def test_year_month_and_slug_values_are_printed(self):
        cases = [
            ("blog:posts_by_year", {"year": 2024}, "Year: 2024"),
            (
                "blog:posts_by_month",
                {"year": 2024, "month": 5},
                "Year: 2024, month: 5",
            ),
            ("blog:post_detail", {"slug": "django-routing"}, "Slug: django-routing"),
        ]

        for route_name, values, printed in cases:
            with self.subTest(route=route_name), patch("builtins.print") as output:
                response = self.client.get(reverse(route_name, kwargs=values))

            self.assertEqual(response.status_code, 200)
            output.assert_called_once_with(printed)
