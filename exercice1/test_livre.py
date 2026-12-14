import unittest
from dataclasses import FrozenInstanceError
from livre import Livre, livre_from_json

class TestLivre(unittest.TestCase):
    def setUp(self):
        self.livre = Livre("1984", "George Orwell", 1949, 9.90)

    def test_to_json(self):
        attendu = '{"titre": "1984", "auteur": "George Orwell", "annee": 1949, "prix": 9.9}'
        self.assertEqual(self.livre.to_json(), attendu)

    def test_immuable(self):
        with self.assertRaises(FrozenInstanceError):
            self.livre.prix = 1.0

    def test_promo(self):
        promo = self.livre.promo(5.0)
        self.assertEqual(promo.prix, 5.0)
        self.assertEqual(self.livre.prix, 9.90)

    def test_from_json(self):
        self.assertEqual(livre_from_json(self.livre.to_json()), self.livre)

    def test_comparaison_prix(self):
        moins_cher = Livre("Dune", "Frank Herbert", 1965, 7.5)
        self.assertEqual(sorted([self.livre, moins_cher]), [moins_cher, self.livre])

if __name__ == "__main__":
    unittest.main()
