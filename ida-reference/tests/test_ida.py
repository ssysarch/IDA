import unittest
import hashlib
import hmac
from model.ida import Monitor

class Tests(unittest.TestCase):
    def setUp(self):
        self.m = Monitor(b'demo key')
        self.n = bytes(32)
        self.m.begin(self.n, 4)

    def test_interrupt(self):
        self.m.read(0, b'ab')
        self.m.interrupt()
        self.m.resume()
        self.m.read(2, b'cd')
        expected = hmac.digest(b'demo key', hashlib.sha3_256(b'IDA-demo-v1\0'+self.n+b'abcd').digest(), 'sha256')
        self.assertEqual(self.m.finish(), expected)
        self.assertIsNone(self.m.finish())

    def test_write_during_irq(self):
        self.m.interrupt()
        self.m.write(1)
        self.m.resume()
        self.m.read(0, b'abcd')
        self.assertIsNone(self.m.finish())

    def test_incomplete(self):
        self.m.read(0, b'ab')
        self.assertIsNone(self.m.finish())

    def test_out_of_order(self):
        self.m.read(2, b'cd')
        self.m.read(0, b'abcd')
        self.assertIsNone(self.m.finish())

    def test_paused_read(self):
        self.m.interrupt()
        self.m.read(0, b'abcd')
        self.m.resume()
        self.assertIsNone(self.m.finish())
