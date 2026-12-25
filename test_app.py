import unittest
from app import get_message

class PipelineTests(unittest.TestCase):
    def test_pipeline_message(self):
        self.assertIn("Pipeline is working!", get_message())

if __name__ == "__main__":
    unittest.main()
