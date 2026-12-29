import unittest
from unittest.mock import patch

from app import create_app, dataset, init_app


class AnimalPatchTests(unittest.TestCase):
    def setUp(self):
        app = create_app('')
        init_app(app)
        self.client = app.test_client()
        animals = dataset.DataSet('animal')
        self.original = {'id': 'a', 'weight': 2, 'tags': ['old'],
                         'owner': {'name': 'John', 'phone': '555'}}
        animals.put('a', self.original)
        replacement = patch.object(dataset, 'theAnimals', animals)
        replacement.start()
        self.addCleanup(replacement.stop)
        self.uri = '/api/v1/animal/a'

    def test_merge_preserves_siblings_and_replaces_arrays(self):
        response = self.client.patch(
            self.uri, content_type='application/merge-patch+json',
            json={'owner': {'phone': None, 'city': 'York'}, 'tags': ['new']})
        expected = {'id': 'a', 'weight': 2, 'tags': ['new'],
                    'owner': {'name': 'John', 'city': 'York'}}
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json(), expected)
        self.assertEqual(self.client.get(self.uri).get_json(), expected)
        self.assertIn('phone', self.original['owner'])

    def test_missing_fields_and_non_object_children(self):
        response = self.client.patch(
            self.uri, json={'id': 'a', 'unknown': None, 'weight': {'kg': 3}})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json()['weight'], {'kg': 3})
        self.assertNotIn('unknown', response.get_json())

    def test_invalid_patch_leaves_storage_unchanged(self):
        for value in [{'id': None}, {'id': 'b'}, [1], 'bad']:
            with self.subTest(value=value):
                response = self.client.patch(self.uri, json=value)
                self.assertEqual(response.status_code, 400)
                self.assertEqual(self.client.get(self.uri).get_json(), self.original)

    def test_empty_patch_keeps_the_entire_animal(self):
        response = self.client.patch(self.uri, json={})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json(), self.original)
        self.assertEqual(self.client.get(self.uri).get_json(), self.original)

    def test_unknown_animal(self):
        response = self.client.patch('/api/v1/animal/missing', json={})
        self.assertEqual(response.status_code, 404)
