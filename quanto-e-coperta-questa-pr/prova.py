import os
import unittest


def scontrino(importi, copia=False):
    return {
        "totale": sum(importi),
        "etichetta": "COPIA" if copia else "ORIGINALE",
    }


class TestScontrino(unittest.TestCase):
    def test_totale_originale(self):
        risultato = scontrino([300, 200])
        self.assertEqual(risultato["totale"], 500)

    def test_stampa_copia(self):
        risultato = scontrino([300, 200], copia=True)
        self.assertEqual(risultato["totale"], 500)


class TestCriterioCopia(unittest.TestCase):
    def test_etichetta_copia(self):
        risultato = scontrino([300, 200], copia=True)
        self.assertEqual(risultato["etichetta"], "COPIA")


if __name__ == "__main__":
    originale = scontrino

    def variante(importi, copia=False):
        risultato = originale(importi, copia)
        mutazione = os.getenv("MUTAZIONE")
        if mutazione == "etichetta":
            risultato["etichetta"] = "ORIGINALE"
        if mutazione == "totale":
            risultato["totale"] += 1
        return risultato

    scontrino = variante
    unittest.main()
