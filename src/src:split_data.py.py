def train_test_split(x, y, test_ratio=0.2):
    """
    Split paired data into train/test sets.
    x and y are equal-length 1D lists.
    """
    n = len(x)
    if n != len(y):  # Check if lengths are not equal
        raise ValueError("x and y must be the same length")
    if test_ratio <= 0 or test_ratio >= 1:
        raise ValueError("test_ratio must be between 0 and 1")
    
    split = int(n * (1 - test_ratio))  # Correctly calculate the split index
    x_train = x[:split]
    x_test = x[split:]
    y_train = y[:split]
    y_test = y[split:]
    
    return x_train, x_test, y_train, y_test

# Test cases added at the bottom of the file
if __name__ == "__main__":
    import unittest

    class TestTrainTestSplit(unittest.TestCase):
        def test_split_ratio(self):
            x = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
            y = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j']
            test_ratio = 0.2
            
            x_train, x_test, y_train, y_test = train_test_split(x, y, test_ratio)
            
            # Verify the split
            self.assertEqual(len(x_test), int(len(x) * test_ratio), "Test set size is incorrect")
            self.assertEqual(len(x_train), len(x) - len(x_test), "Train set size is incorrect")
            self.assertEqual(len(y_test), int(len(y) * test_ratio), "Test set size is incorrect")
            self.assertEqual(len(y_train), len(y) - len(y_test), "Train set size is incorrect")
        
        def test_invalid_lengths(self):
            x = [1, 2, 3]
            y = ['a', 'b']
            with self.assertRaises(ValueError):
                train_test_split(x, y, 0.2)
        
        def test_invalid_test_ratio(self):
            x = [1, 2, 3, 4, 5]
            y = ['a', 'b', 'c', 'd', 'e']
            with self.assertRaises(ValueError):
                train_test_split(x, y, -0.1)
            with self.assertRaises(ValueError):
                train_test_split(x, y, 1.5)

    unittest.main()