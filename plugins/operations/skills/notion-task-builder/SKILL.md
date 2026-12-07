---
name: "notion-task-builder"
description: "Trasforma appunti, idee o richieste grezze in un'attività Notion sintetica e pronta da incollare: tipo, titolo, descrizione breve, checklist e solo i dettagli indispensabili (diagramma Mermaid solo se serve). Usala per task, ticket o attività da creare: sviluppo, automazioni, documenti, rendicontazione, operazioni interne, aggiornamenti, reminder, richieste."
---

# Notion Task Builder

Trasforma il materiale dell'utente (appunti, trascrizioni, messaggi, requisiti) in un'attività **pronta da incollare su Notion**.

Principio guida: **chi apre il task deve leggere poco e fare subito.** Solo le informazioni indispensabili, brevi, dirette e, quando possibile, visive (checklist, tabelle, grassetti). Ogni riga che non aiuta a eseguire va tolta.

## Passo 0: capire il tipo di task

Prima di scrivere, identifica il tipo di attività: decide struttura, lunghezza e se serve un diagramma.

| Tipo | Esempi | Sezioni tipiche | Diagramma |
|---|---|---|---|
| **Sviluppo** | feature, bug, deploy, integrazione API | Checklist, Soluzione, Requisiti | Solo per architetture o flussi complessi |
| **Automazione** | flussi n8n/Make/Zapier, script, sync tra tool | Checklist, Flusso (trigger → azioni → output), Strumenti | Sì se il flusso ha ramificazioni |
| **Documentale / Dati** | documento, report, presentazione, dataset | Checklist, Struttura/contenuti, Fonti, Formato e consegna | No |
| **Rendicontazione** | ore, spese, SAL, bandi, report periodici | Checklist, Periodo, Dati da raccogliere (tabella), Scadenza e destinatario | No |
| **Operativo interno** | procedure, acquisti, onboarding, pratiche | Checklist, Chi fa cosa, Riferimenti | Solo se ci sono più attori o approvazioni |
| **Aggiornamento** | dati, listini, sito, software, configurazioni | Cosa cambia (prima → dopo), Dove, Verifica | No |
| **Reminder** | scadenze, follow-up, rinnovi | Cosa, quando, riferimento | Mai |
| **Richiesta** | chiedere info/materiale, inviare una mail | A chi, cosa, entro quando | Mai |

- **Tipo chiaro dal materiale:** procedi senza chiedere.
- **Tipo non chiaro:** prima di scrivere fai **una sola domanda breve** all'utente con l'elenco dei tipi (es. "Che tipo di task è? Sviluppo, Automazione, Documentale, Rendicontazione, Operativo, Aggiornamento, Reminder, Richiesta"). Non generare il task finché non risponde.
- Se il task è a cavallo tra due tipi, scegli quello prevalente.

## Output

Formato di risposta:

```
**Tipo:** <tipo>

**Titolo:** <titolo>

**Descrizione:** <descrizione>

**Contenuto pagina:**
````markdown
<contenuto>
````
```

Tipo, titolo e descrizione restano fuori dal blocco: vanno in campi separati di Notion. Il contenuto va in un unico blocco con **quattro backtick**, così eventuali blocchi ```mermaid interni non lo rompono e si copia con un clic.

Se mancano informazioni, aggiungi **dopo** il blocco una sezione "Da chiarire" con al massimo 3-4 domande secche.

### Titolo
- **3-8 parole**, inizia con un verbo all'infinito (es. "Richiedere a Marco dati fatturato Q3").
- Niente punteggiatura finale, emoji o parole riempitive.

### Descrizione
- **1-2 frasi, massimo ~40 parole.**
- Dice l'**obiettivo** (e il problema, se serve a capirlo). È ciò che si legge nella vista database: deve bastare a capire il senso del task.
- Non ripeterla nel contenuto.

### Contenuto pagina

**1. Checklist in cima (se il task ha più passi o fasi)**
- Prima cosa della pagina, sotto `## Checklist`, con voci `- [ ]`.
- **3-8 voci**, ognuna di **massimo 6 parole**, verbo + risultato (es. "Configurare health check", "Inviare report a Laura").
- In ordine di esecuzione. Se le voci superano 8, raggruppa per fase (`**Fase 1 – Setup**`) invece di allungare.
- La checklist **sostituisce** l'elenco dei passaggi: non ripetere gli stessi step in un'altra sezione. Aggiungi dettagli solo dove una voce non è autoesplicativa.
- Task a singola azione (reminder, richiesta semplice): niente checklist.

**2. Solo le sezioni utili** (vedi tabella dei tipi). Niente `Contesto`, `Impatto` o `Risultato atteso` se non aggiungono qualcosa che la descrizione non dice già.

**Limiti di lunghezza indicativi** (escluso l'eventuale diagramma):

| Tipo | Contenuto massimo |
|---|---|
| Reminder, Richiesta | ~6 righe |
| Aggiornamento, Documentale, Rendicontazione, Operativo | ~20 righe |
| Sviluppo, Automazione | ~35 righe |

Se superi il limite, taglia prima le spiegazioni, poi le sezioni secondarie. I dettagli concreti non si tagliano mai.

## Come scrivere

- **Una riga, un'informazione.** Elenchi puntati brevi (massimo ~15 parole per voce), niente paragrafi.
- **Visivo prima che testuale:** checklist per le azioni, tabelle per i confronti (prima → dopo, dato → fonte, chi → cosa → quando), `**Etichetta:** valore` per i dati chiave.
- **Tieni sempre i dettagli concreti:** nomi di servizi, file, link, endpoint, versioni, importi, date, persone di riferimento. Sono la parte che serve di più a chi esegue.
- **Togli:** premesse, motivazioni ripetute, frasi di cortesia, spiegazioni di cose ovvie per chi farà il task.
- `> **Nota:** ...` solo per un rischio o vincolo che, se ignorato, fa sbagliare il task. Massimo una o due per pagina.
- **Non inventare.** Ciò che manca va come `[da definire]` nel punto giusto e in "Da chiarire". Una proposta tecnica va bene se l'utente la chiede, presentata come proposta.
- Italiano, tono diretto, forma impersonale o all'infinito.

## Diagrammi Mermaid: solo se servono

Il diagramma è un'eccezione. Aggiungilo **solo** se il task ha almeno uno di questi:
- un flusso con **ramificazioni o decisioni** (se/allora) difficili da seguire a parole;
- un'**architettura** con 3 o più sistemi collegati;
- un **processo con più attori** che si passano il lavoro (approvazioni, handoff).

Se la checklist o una tabella bastano, **niente diagramma**. Mai per reminder, richieste, mail, aggiornamenti o documenti. Di norma **uno solo** per task; due solo per task di sviluppo davvero complessi.

| Cosa mostrare | Tipo |
|---|---|
| Architettura, sistemi collegati | `flowchart LR` con `subgraph` |
| Processo con decisioni | `flowchart TD` con nodi `{"...?"}` |
| Scambi nel tempo tra attori/servizi | `sequenceDiagram` |
| Stati e transizioni | `stateDiagram-v2` |
| Tabelle e relazioni | `erDiagram` |

Regole perché si veda bene su Notion:
- Etichette tra virgolette e corte (2-4 parole): `A["Reverse Proxy"]`, `-->|"OK"|`. Usa `<br/>` per andare a capo.
- **Massimo ~10 nodi.** Se ne servono di più, il diagramma sta spiegando troppo: semplifica.
- `-.->` per elementi opzionali o futuri.
- Colora solo i nodi chiave:
  - Nuovo / OK: `fill:#dcfce7,stroke:#16a34a,color:#166534`
  - Vecchio / attenzione: `fill:#fef3c7,stroke:#d97706,color:#92400e`
  - Ingresso / infrastruttura: `fill:#dbeafe,stroke:#2563eb,color:#1e40af`
  - Errore / da rimuovere: `fill:#fee2e2,stroke:#dc2626,color:#991b1b`
- Rileggi la sintassi prima di consegnare: ogni nodo esiste, ogni freccia ha senso.

## Esempi di riferimento

### Esempio 1: Sviluppo (task complesso)

**Tipo:** Sviluppo

**Titolo:** Implementare deploy Blue-Green senza downtime

**Descrizione:** Ogni rilascio oggi interrompe il servizio e chiude WebSocket ed elaborazioni in corso. Obiettivo: aggiornare l'app senza downtime, spegnendo la vecchia versione solo a operazioni concluse.

````markdown
## Checklist

- [ ] Configurare Compose con Blue e Green
- [ ] Configurare switch sul reverse proxy
- [ ] Aggiungere health check pre-switch
- [ ] Implementare connection draining
- [ ] Automatizzare shutdown vecchia versione
- [ ] Testare rollback
- [ ] Aumentare RAM/CPU della VM

## Soluzione

Docker Compose + reverse proxy (Nginx o Traefik) su **una sola VM Google Cloud**.

- **Proxy:** instrada HTTPS e WebSocket verso la versione attiva.
- **Blue:** vecchia versione, completa le connessioni già aperte.
- **Green:** nuova versione, riceve le nuove connessioni.
- **Database:** condiviso, migrazioni compatibili tra versioni.

```mermaid
flowchart TD
    D["Deploy Green"] --> H{"Health check OK?"}
    H -->|"No"| R["Stop Green<br/>Blue resta attiva"]
    H -->|"Sì"| S["Switch proxy su Green"]
    S --> C{"Attività su Blue = 0?"}
    C -->|"No"| C
    C -->|"Sì"| X["Shutdown Blue"]

    style S fill:#dcfce7,stroke:#16a34a,color:#166534
    style R fill:#fee2e2,stroke:#dc2626,color:#991b1b
```

## Requisiti

- Switch del proxy senza interruzione.
- Graceful shutdown con tracciamento di richieste e job attivi.
- Rollback possibile finché Blue è attiva.

> **Nota:** per i WebSocket prevedere riconnessione lato client o un timeout massimo di drenaggio.
````

### Esempio 2: Richiesta (task semplice)

**Tipo:** Richiesta

**Titolo:** Richiedere a Marco dati fatturato Q3

**Descrizione:** Servono i dati di fatturato del terzo trimestre per chiudere il report trimestrale.

````markdown
- **A chi:** Marco (amministrazione)
- **Cosa:** export fatturato luglio–settembre, suddiviso per cliente
- **Formato:** Excel
- **Entro:** venerdì 27/11
````

Niente checklist, niente diagramma: è una singola azione.

### Esempio 3: Aggiornamento (tabella al posto del testo)

````markdown
## Checklist

- [ ] Aggiornare prezzi sul gestionale
- [ ] Aggiornare listino PDF sul sito
- [ ] Avvisare il commerciale

| Prodotto | Prima | Dopo |
|---|---|---|
| Piano Base | 29 € | 32 € |
| Piano Pro | 59 € | 65 € |

**Decorrenza:** 01/01/2027
````

## Più attività insieme

Se il materiale contiene più attività (es. trascrizione di una riunione), elenca prima i task individuati in una riga ciascuno, poi produci ogni task separato da `---`. Se un'attività è troppo grande, proponi come dividerla.

## Controllo finale

- Il tipo è chiaro (o l'ho chiesto)?
- Titolo di 3-8 parole, descrizione di 1-2 frasi?
- Se ci sono più passi, la checklist è in cima con voci di massimo 6 parole?
- Ogni riga serve a eseguire il task? Ho rispettato il limite di lunghezza del tipo?
- Il diagramma c'è solo se serve davvero (e con sintassi valida)?
- Nulla di inventato; i buchi sono `[da definire]` e in "Da chiarire"?
