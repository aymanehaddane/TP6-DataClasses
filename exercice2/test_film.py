import unittest
from dataclasses import FrozenInstanceError
from film import Film, favoris_to_json, favoris_from_json

class TestFilm(unittest.TestCase):
    def setUp(self):
        self.film = Film("Inception", "Christopher Nolan", 2010, 8.8)

    def test_creation(self):
        self.assertEqual(self.film.titre, "Inception")
        self.assertEqual(self.film.note, 8.8)

    def test_immuable(self):
        with self.assertRaises(FrozenInstanceError):
            self.film.note = 5

    def test_slots(self):
        self.assertFalse(hasattr(self.film, "__dict__"))

    def test_to_json(self):
        attendu = '{"titre": "Inception", "realisateur": "Christopher Nolan", "annee": 2010, "note": 8.8}'
        self.assertEqual(self.film.to_json(), attendu)

    def test_est_classique(self):
        self.assertTrue(Film("A", "B", 1999, 5).est_classique())
        self.assertFalse(Film("A", "B", 2000, 5).est_classique())

    def test_note_limites_valides(self):
        Film("A", "B", 2000, 0)
        Film("A", "B", 2000, 10)

    def test_note_hors_limites(self):
        with self.assertRaises(ValueError):
            Film("A", "B", 2000, -0.1)
        with self.assertRaises(ValueError):
            Film("A", "B", 2000, 10.1)

    def test_valeurs_nulles(self):
        with self.assertRaises(TypeError):
            Film(None, "B", 2000, 5)
        with self.assertRaises(TypeError):
            Film("A", None, 2000, 5)
        with self.assertRaises(TypeError):
            Film("A", "B", None, 5)
        with self.assertRaises(TypeError):
            Film("A", "B", 2000, None)

    def test_types_invalides(self):
        with self.assertRaises(TypeError):
            Film("A", "B", "2000", 5)
        with self.assertRaises(TypeError):
            Film("A", "B", 2000, "bonne")
        with self.assertRaises(TypeError):
            Film(123, "B", 2000, 5)

    def test_chaines_vides(self):
        with self.assertRaises(ValueError):
            Film("", "B", 2000, 5)

    def test_comparaison_note(self):
        faible = Film("A", "B", 2000, 3)
        self.assertTrue(faible < self.film)
        self.assertEqual(sorted([self.film, faible]), [faible, self.film])

    def test_from_json(self):
        self.assertEqual(Film.from_json(self.film.to_json()), self.film)

    def test_from_json_invalide(self):
        with self.assertRaises(ValueError):
            Film.from_json('{"titre": "A", "realisateur": "B", "annee": 2000, "note": 20}')

    def test_favoris(self):
        favoris = [self.film, Film("Matrix", "Wachowski", 1999, 8.7)]
        self.assertEqual(favoris_from_json(favoris_to_json(favoris)), favoris)

    def test_favoris_vide(self):
        self.assertEqual(favoris_from_json(favoris_to_json([])), [])

if __name__ == "__main__":
    unittest.main()
