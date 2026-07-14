from django.test import SimpleTestCase
from django.urls import reverse


class FitnessPageTests(SimpleTestCase):
    def test_main_pages_load_successfully(self):
        page_names = [
            'home',
            'membership',
            'trainers',
            'supplements',
            'contact',
        ]

        for page_name in page_names:
            with self.subTest(page=page_name):
                response = self.client.get(reverse(page_name))
                self.assertEqual(response.status_code, 200)

# Create your tests here.
