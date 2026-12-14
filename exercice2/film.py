from dataclasses import dataclass, asdict
import json

@dataclass(frozen=True, slots=True)
class Film:
    titre: str
    realisateur: str
    annee: int
    note: float

    def __post_init__(self):

        if not isinstance(self.titre, str) or not isinstance(self.realisateur, str):
            raise TypeError("titre et realisateur doivent etre des chaines")
        if isinstance(self.annee, bool) or not isinstance(self.annee, int):
            raise TypeError("annee doit etre un entier")
        if isinstance(self.note, bool) or not isinstance(self.note, (int, float)):
            raise TypeError("note doit etre un nombre")

        if self.titre == "" or self.realisateur == "":
            raise ValueError("titre et realisateur ne doivent pas etre vides")
        if not 0 <= self.note <= 10:
            raise ValueError("note doit etre entre 0 et 10")

    def to_json(self):
        return json.dumps(asdict(self), ensure_ascii=False)

    def est_classique(self):
        return self.annee < 2000

    def __lt__(self, autre):
        return self.note < autre.note

    @classmethod
    def from_json(cls, texte):
        return cls(**json.loads(texte))

def favoris_to_json(films):
    return json.dumps([asdict(f) for f in films], ensure_ascii=False)

def favoris_from_json(texte):
    return [Film(**d) for d in json.loads(texte)]
