import unittest
from analyse import summarise

class TestPopulation(unittest.TestCase):
    def test_weighted_growth(self):
        rows=[{"CCA3":"A","Continent":"X","1970 Population":"100","2022 Population":"200"},{"CCA3":"B","Continent":"X","1970 Population":"900","2022 Population":"900"}]
        self.assertEqual(summarise(rows)[0]["growth_pct"],10)
    def test_duplicate(self):
        row={"CCA3":"A","Continent":"X","1970 Population":"1","2022 Population":"2"}
        with self.assertRaises(ValueError):
            summarise([row,row])

    def test_missing_endpoint(self):
        rows=[{"CCA3":"A","Continent":"X","1970 Population":"100","2022 Population":"200"},{"CCA3":"B","Continent":"X","1970 Population":"900","2022 Population":""}]
        result=summarise(rows)[0]
        self.assertEqual(result["growth_pct"],100)
        self.assertEqual(result["excluded_incomplete_countries"],1)
