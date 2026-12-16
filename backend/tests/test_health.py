import os,sys,unittest
sys.path.insert(0,os.path.dirname(os.path.dirname(__file__)))
from app import app

class HealthTest(unittest.TestCase):
    def test_health_endpoint(self):
        response=app.test_client().get('/api/health')
        self.assertEqual(response.status_code,200)
        self.assertEqual(response.get_json()['status'],'ok')

if __name__=='__main__': unittest.main()
