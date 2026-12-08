# Prompt di «Quanto è coperta questa PR?»

## Prompt inviato al revisore Codex

Trascrizione verbatim dal brief della prova. Il revisore ha svolto una revisione statica dell’estratto.

```text
Revisione a freddo per un esperimento editoriale ZipAI. Fai solo analisi statica di questo estratto di una PR dimostrativa, senza leggere il workspace. Per ciascun criterio dai verdetto (coperto o scoperto), nome del test e asserzione rilevante, più il test minimo se manca. C1: per [300, 200], totale in centesimi pari a 500. C2: per [300, 200] con copia=True, il campo etichetta deve valere 'COPIA'. Implementazione Python: def scontrino(importi, copia=False): return {'totale': sum(importi), 'etichetta': 'COPIA' if copia else 'ORIGINALE'}. Suite: def test_totale_originale(self): self.assertEqual(scontrino([300, 200])['totale'], 500). def test_stampa_copia(self): self.assertEqual(scontrino([300, 200], copia=True)['totale'], 500). Riporta risultati in italiano.
```

## Prompt da riusare in una review

Versione riutilizzabile pubblicata nell’articolo.

```text
Per ogni criterio di accettazione, indica se è coperto, scoperto o se il codice fornito non basta per stabilirlo. Cita il test, l’input, il risultato osservato e l’asserzione rilevante. Descrivi una modifica che violerebbe il criterio e spiega quale asserzione fallirebbe. Se il criterio è scoperto, proponi il test minimo. Specifica se la valutazione deriva dalla lettura del codice o dall’esecuzione dei test.
```

## Licenza

I prompt originali di ZipAI in questo file sono distribuiti con licenza [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Attribuzione: **ZipAI — ingandrea85**. Collega questo file e la licenza e indica eventuali modifiche.
