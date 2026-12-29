# Upgrade: dalla stima del prezzo alla trattativa

Stato: **proposta, niente ancora implementato** (29/12/2026). Branch: `upgrade-trattativa`.

## Idea

Oggi il programma dice se un prezzo è giusto, poi si ferma. L'upgrade aggiunge il passo dopo: usare la stima e gli annunci simili per trattare.

Spunti:
- [Guida "Fai comprare l'auto a Claude"](https://bot-instagram.filippo-fattoruso-ai.workers.dev/auto): prompt, email e trucchi dei venditori, in italiano. Pensata soprattutto per nuovo e km 0.
- [car-negotiation-skill](https://github.com/IdentityCop/car-negotiation-skill): il progetto originale, licenza MIT. Se ne riusiamo dei testi va riportata la nota di licenza.

Sul nuovo si mettono in gara preventivi per la stessa auto. Sull'usato ogni auto è diversa: la leva è "auto simili stanno a X €", cioè i dati che questo progetto ha già.

## 1. Correggere la stima (da fare per prima)

**Problema.** `valuta()` in `pipeline.py` stima tutti gli annunci, compreso l'80% usato per addestrare la Random Forest. Su quelli la stima si avvicina troppo al prezzo richiesto e nasconde parte degli affari.

Misure con `verifica_stima.py` (OOF = ogni annuncio stimato da un modello che non l'ha mai visto):

| Modello | Errore mediano oggi | Errore mediano OOF | Risparmio mediano oggi | Risparmio mediano OOF | Verdetti diversi |
|---|---|---|---|---|---|
| Opel Corsa | 280 € | 912 € | 384 € | 1.012 € | 15% |
| Audi A3 | 374 € | 1.224 € | 514 € | 1.275 € | 17% |
| Toyota Yaris | 242 € | 754 € | 378 € | 873 € | 18% |

Il risparmio mediano è calcolato sugli annunci segnati come convenienti.

- [ ] Usare stime fuori campione per la classifica, tenendo le auto identiche nello stesso gruppo (`GroupKFold`)
- [ ] Sostituire la soglia fissa di 100 € di `is_conveniente` con una legata all'errore di ciascun modello
- [ ] Controllare le righe con caratteristiche identiche (circa 1 su 4 nei tre modelli provati): stesso annuncio su più siti o auto diverse?
- [ ] Ripetere la verifica su tutti i 15 modelli e rigenerare la dashboard

## 2. "Prepara la trattativa" nella dashboard

Dai dati di un annuncio:
- [ ] prezzo da proporre e prezzo massimo, con il margine di errore visibile
- [ ] 3-5 annunci simili come prova (anni, km, allestimento, carburante), con link e data di raccolta
- [ ] email pronta da copiare, che cita solo annunci veri
- [ ] prompt da copiare in Claude con i dati dell'auto già compilati

## 3. Controlli per l'usato

- [ ] Lista da verificare: tagliandi, chilometri certificati, incidenti, fermo amministrativo, garanzia, passaggio di proprietà
- [ ] Risposte pronte ai trucchi più comuni: rata al posto del prezzo, sconto solo con finanziamento, spese aggiunte, "solo per oggi", caparra

## Da ricordare

- I prezzi raccolti sono quelli **richiesti**, non quelli di vendita.
- Gli annunci sono una fotografia del giorno di raccolta: prima di citarne uno va controllato che sia ancora online.

## Da decidere

- Quanto sotto la stima deve partire la proposta?
- La trattativa va nella dashboard attuale o in una pagina separata?

## Da dove ripartire

```bash
git switch upgrade-trattativa && git pull
python upgrade/verifica_stima.py . Opel_Corsa
```
