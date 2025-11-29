from django.test import TestCase
from .scoring import calculate_priority
from datetime import date, timedelta

class ScoringTests(TestCase):
    def test_overdue_task_has_high_score(self):
        t = {"title":"a","due_date": date.today() - timedelta(days=1),"estimated_hours":2,"importance":5,"dependencies":[]}
        self.assertTrue(calculate_priority(t) > 30)

    def test_low_effort_quick_win(self):
        t = {"title":"q","due_date": date.today() + timedelta(days=10),"estimated_hours":1,"importance":3,"dependencies":[]}
        self.assertTrue(calculate_priority(t) > 10)

    def test_dependencies_increase_score(self):
        t = {"title":"d","due_date": date.today() + timedelta(days=5),"estimated_hours":4,"importance":4,"dependencies":[1,2]}
        self.assertTrue(calculate_priority(t) >= calculate_priority({**t,"dependencies":[]}))

