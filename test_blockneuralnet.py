# test_blockneuralnet.py
"""
Tests for BlockNeuralNet module.
"""

import unittest
from blockneuralnet import BlockNeuralNet

class TestBlockNeuralNet(unittest.TestCase):
    """Test cases for BlockNeuralNet class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = BlockNeuralNet()
        self.assertIsInstance(instance, BlockNeuralNet)
        
    def test_run_method(self):
        """Test the run method."""
        instance = BlockNeuralNet()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
