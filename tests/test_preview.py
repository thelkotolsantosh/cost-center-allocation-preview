import unittest
from allocation import preview, unique


def split(amount, weights):
    return preview(dict(source="HQ", amount_minor=amount, weights=weights))


class AllocationTests(unittest.TestCase):
    def test_example(self):
        self.assertEqual([r["debit"] for r in split(10001, {"A":3,"B":2,"C":1})], [0,5000,3334,1667])

    def test_tie(self):
        self.assertEqual(split(1, {"Z":1,"A":1})[1], dict(center="A",debit=1,credit=0))

    def test_conservation(self):
        for amount in range(1,300):
            rows = split(amount, {"A":5,"B":19,"C":7})
            self.assertEqual(sum(r["credit"] for r in rows), sum(r["debit"] for r in rows))

    def test_invalid(self):
        for amount, weights in [(True,{"A":1}),(0,{"A":1}),(1,{}),(1,{"HQ":1}),(1,{"A":0})]:
            with self.assertRaises(ValueError):
                split(amount, weights)

    def test_duplicates(self):
        with self.assertRaises(ValueError):
            unique([("A",1),("A",2)])
