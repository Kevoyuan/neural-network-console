import sys
import os
import unittest

# Add src/webapp to path so we can import app
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../src/webapp')))

from app import app
from component_parser import ComponentParser

class TestEditorAPI(unittest.TestCase):
    def setUp(self):
        app.testing = True
        self.app = app.test_client()

    def test_get_components(self):
        response = self.app.get('/api/components')
        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertIsInstance(data, list)
        self.assertGreater(len(data), 0)

        # Check basic categories
        cat_names = [c['name'] for c in data]
        self.assertIn('Basic', cat_names)
        self.assertIn('Activation', cat_names)

        # Check Convolution component
        basic_cat = next(c for c in data if c['name'] == 'Basic')
        self.assertGreater(len(basic_cat['components']), 0)
        conv = next((c for c in basic_cat['components'] if c['name'] == 'Convolution'), None)
        self.assertIsNotNone(conv)
        self.assertIn('properties', conv)

    def test_save_project(self):
        content = """[General]
IsSample=0
[Engine]
SDeepEngineType=NNabla
[Network_Global]
NumLayer=1
[Layer_0]
ID=0
Type=Input
Position_0=0
Position_1=0
Position_2=100
Position_3=50
NumProperty=0
"""
        response = self.app.post('/save_project', json={
            'filename': 'test_save.sdcproj',
            'content': content
        })
        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertEqual(data['message'], 'Saved')

        # Verify file exists
        file_path = os.path.join(os.path.dirname(__file__), '../src/webapp/uploads/test_save.sdcproj')
        self.assertTrue(os.path.exists(file_path))
        with open(file_path, 'r') as f:
            saved_content = f.read()
        self.assertEqual(saved_content, content)

        # Clean up
        if os.path.exists(file_path):
            os.remove(file_path)

if __name__ == '__main__':
    unittest.main()
