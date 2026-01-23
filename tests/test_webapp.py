import sys
import os
import unittest

# Add src/webapp to path so we can import app
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../src/webapp')))

from app import app

class TestWebApp(unittest.TestCase):
    def setUp(self):
        app.testing = True
        self.app = app.test_client()

    def test_upload_and_convert(self):
        project_file = 'samples/sample_project/tutorial/basics/01_logistic_regression.sdcproj'

        # Test Upload
        with open(project_file, 'rb') as f:
            response = self.app.post('/upload', data={'file': f})

        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertIn('filename', data)
        filename = data['filename']
        print(f"Uploaded filename: {filename}")

        # Test Convert
        response = self.app.post('/convert', json={'filename': filename})
        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertIn('code', data)
        self.assertIn('def network', data['code'])
        print("Conversion successful. Code snippet:")
        print(data['code'][:100])

        # Test Train
        response = self.app.post('/train', json={'filename': filename})
        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertIn('script', data)
        self.assertIn('def train', data['script'])
        print("Training script generated.")

if __name__ == '__main__':
    unittest.main()
