
from django.test import TestCase
from django.urls import reverse


class CalculatorTests(TestCase):

    def test_homepage(self):
        response = self.client.get(reverse("calculator"))
        self.assertEqual(response.status_code, 200)

    def test_addition(self):
        response = self.client.post(reverse("calculator"), {
            "num1": "10",
            "num2": "5",
            "operator": "+"
        })
        self.assertEqual(response.context["result"], 15)

    def test_subtraction(self):
        response = self.client.post(reverse("calculator"), {
            "num1": "10",
            "num2": "5",
            "operator": "-"
        })
        self.assertEqual(response.context["result"], 5)

    def test_multiplication(self):
        response = self.client.post(reverse("calculator"), {
            "num1": "10",
            "num2": "5",
            "operator": "*"
        })
        self.assertEqual(response.context["result"], 50)

    def test_division(self):
        response = self.client.post(reverse("calculator"), {
            "num1": "10",
            "num2": "5",
            "operator": "/"
        })
        self.assertEqual(response.context["result"], 2)

    def test_division_by_zero(self):
        response = self.client.post(reverse("calculator"), {
            "num1": "10",
            "num2": "0",
            "operator": "/"
        })
        self.assertContains(response, "Cannot divide by zero!")

    def test_modulus_by_zero(self):
        response = self.client.post(reverse("calculator"), {
            "num1": "10",
            "num2": "0",
            "operator": "%"
        })
        self.assertContains(response, "Cannot divide by zero!")
