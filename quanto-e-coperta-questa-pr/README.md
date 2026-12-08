# Quanto è coperta questa PR?

Esempio di [ZipAI](https://zipaiblog.ing-bortoluzzi-andrea.workers.dev/blog/quanto-e-coperta-questa-pr/) su due criteri di accettazione e le asserzioni che li verificano.

- **C1.** Per `[300, 200]`, il totale vale 500 centesimi.
- **C2.** Per `[300, 200]` con `copia=True`, il campo `etichetta` vale `"COPIA"`.

## Riproduci la prova

Servono Python 3.9 o successivo e una shell POSIX. La prova originale è stata eseguita con Python 3.9.6. Lo script usa solo la libreria standard. Esegui i cinque comandi da questa cartella, con `MUTAZIONE` inizialmente non impostata (`unset MUTAZIONE`).

| Comando | Esito atteso | Uscita |
| --- | --- | --- |
| `python3 prova.py TestScontrino` | 2 test passano | 0 |
| `MUTAZIONE=etichetta python3 prova.py TestScontrino` | 2 test passano anche con l’etichetta errata | 0 |
| `MUTAZIONE=totale python3 prova.py TestScontrino` | 2 test falliscono con `501 != 500` | 1 |
| `python3 prova.py TestScontrino TestCriterioCopia` | 3 test passano | 0 |
| `MUTAZIONE=etichetta python3 prova.py TestScontrino TestCriterioCopia` | 2 test passano. Fallisce solo `test_etichetta_copia` con `'ORIGINALE' != 'COPIA'` | 1 |

Il controllo aggiunto verifica direttamente il campo `etichetta`. Le mutazioni cambiano il risultato restituito alla suite nella singola esecuzione.

## Materiali e licenze

- [Script Python](prova.py), licenza [MIT](../LICENSE).
- [Prompt inviato e versione riutilizzabile](prompts.md), licenza [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Attribuzione: **ZipAI — ingandrea85**.
