from dataclasses import dataclass, asdict, replace
import json

@dataclass(frozen=True, slots=True)
class Livre:
    titre: str
    auteur: str
    annee: int
    prix: float

    def to_json(self):
        return json.dumps(asdict(self), ensure_ascii=False)

    def promo(self, prix_reduit):
        return replace(self, prix=prix_reduit)

    def __lt__(self, autre):
        return self.prix < autre.prix

def livre_from_json(texte):
    return Livre(**json.loads(texte))

if __name__ == "__main__":
    livre = Livre("1984", "George Orwell", 1949, 9.90)
    print(livre.to_json())
    print(livre.promo(5.0))
    print(livre_from_json(livre.to_json()) == livre)
    livres = [livre, Livre("Dune", "Frank Herbert", 1965, 7.5)]
    print([l.titre for l in sorted(livres)])
