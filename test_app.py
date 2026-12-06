import unittest
from app import app, engine

class Tests(unittest.TestCase):
    def test_home(self):
        self.assertEqual(app.test_client().get('/').status_code, 200)
    def test_recommendations(self):
        results = engine.recommend('Interstellar')
        self.assertTrue(results)
        self.assertNotIn('Interstellar', [r['title'] for r in results])
    def test_api(self):
        self.assertEqual(app.test_client().get('/api/recommend?title=Interstellar').status_code, 200)
        self.assertEqual(app.test_client().get('/api/recommend?title=missing').status_code, 400)
