import unittest
from main import app

class TestRAG(unittest.TestCase):
    def test_rag_flow(self):
        inputs = {"question": "AI workflow", "iteration_count": 0}
        result = app.invoke(inputs)
        
        self.assertIn("generation", result)
        self.assertTrue(len(result["documents"]) > 0)
        print("Test passed: RAG flow completed successfully.")

if __name__ == "__main__":
    unittest.main()
