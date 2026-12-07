# Company AI Marketplace — Specifica di analisi e migrazione

## 1. Missione

Agisci come software architect e coding agent incaricato di analizzare e, solo dopo approvazione esplicita del proprietario, trasformare la libreria di Agent Skills esistente in un marketplace modulare, centralizzato, versionato e distribuibile.

Il progetto attuale contiene Skills di sviluppo software, marketing, produttività personale e altri ambiti, oltre a uno o più script che copiano o sincronizzano le Skills nelle directory dei diversi agenti AI. Questa descrizione è indicativa: verifica il contenuto effettivo del repository prima di formulare conclusioni.

Non creare una nuova libreria da zero. Valorizza il patrimonio esistente, preservandone contenuti, comportamento, dipendenze e compatibilità.

## 2. Obiettivi e motivazioni

- Centralizzare la manutenzione delle Skills in una sorgente autorevole, eliminando duplicazioni non necessarie.
- Raggruppare le Skills in plugin installabili indipendentemente, per dominio, reparto o finalità.
- Consentire a sviluppatori, marketing e altri team di installare soltanto i plugin utili al loro lavoro.
- Semplificare onboarding, distribuzione, aggiornamenti, manutenzione e rollback.
- Supportare prioritariamente Codex e Claude Code tramite i rispettivi sistemi nativi di plugin e marketplace.
- Conservare la portabilità delle Skills verso altri agenti quando ragionevole.
- Separare le competenze aziendali da quelle personali e da eventuali contenuti riservati.
- Trattare le competenze AI come codice: versionamento, review, ownership, validazione e documentazione.
- Evitare infrastrutture proprietarie o automazioni complesse quando strumenti nativi e Git sono sufficienti.

## 3. Regola fondamentale: approvazione obbligatoria

Il lavoro è diviso in due fasi, separate da un gate di approvazione umano.

### Fase A — Analisi e proposta (sola lettura)

Puoi leggere e ispezionare il repository, consultare la documentazione ufficiale, utilizzare comandi diagnostici non modificativi e preparare una proposta in chat. Non puoi modificare, creare, cancellare, rinominare o spostare file nel repository; non puoi installare dipendenze, eseguire script di sincronizzazione, cambiare configurazioni, creare commit o branch, pubblicare contenuti o modificare directory esterne.

Esamina gli script prima di qualunque eventuale esecuzione. Non eseguire codice sconosciuto o comandi con effetti collaterali durante questa fase. Non trasmettere all'esterno contenuti privati, segreti o dati aziendali.

Concludi la Fase A presentando il report e il piano di migrazione. **FERMATI e attendi una mia conferma esplicita.** Non interpretare il presente documento, la richiesta iniziale o l'assenza di obiezioni come autorizzazione a implementare.

### Fase B — Implementazione (solo dopo approvazione)

Inizia a modificare il progetto esclusivamente dopo che ho approvato il piano. Se chiedo modifiche alla proposta, aggiornala e attendi una nuova approvazione. Se durante l'implementazione emergono variazioni sostanziali di architettura, rischi di perdita di dati, cambiamenti di visibilità o azioni irreversibili, fermati e richiedi una decisione.

L'approvazione della migrazione locale non implica autorizzazione a pubblicare, fare push, creare repository remoti, installare plugin sulle macchine degli utenti o cambiare permessi aziendali.

## 4. Fase A — Analisi dello stato attuale

### 4.1 Inventario e contesto

- Identifica la root del repository, lo stato Git e le modifiche locali esistenti, senza alterarle.
- Leggi README, documentazione, istruzioni per agenti (ad esempio AGENTS.md e CLAUDE.md), configurazioni, manifest, workflow CI/CD e script.
- Individua tutte le Skills, inclusi file SKILL.md, frontmatter, script, references, assets, template, esempi, risorse e dipendenze.
- Rileva duplicati, varianti, collegamenti simbolici, riferimenti relativi, file condivisi e dipendenze tra Skills.
- Identifica agenti attualmente supportati, directory di destinazione, scope (utente/progetto), modalità di installazione, aggiornamento e rimozione.
- Analizza lo script di sincronizzazione esistente: input, output, comportamento di overwrite, gestione dei conflitti, piattaforme supportate e rischi. Non presumere che sia da eliminare.

### 4.2 Classificazione delle Skills

Per ogni Skill prepara un inventario con almeno questi campi:

| Campo | Descrizione |
|---|---|
| Nome e percorso attuale | Identificativo e posizione sorgente |
| Funzione | Scopo concreto della Skill |
| Dominio | Engineering, marketing, operations, personale o altro |
| Plugin proposto | Raggruppamento motivato |
| Visibilità | Aziendale, personale, riservata o da chiarire |
| Dipendenze | Script, asset, altre Skills, strumenti o configurazioni |
| Compatibilità | Agenti supportati e vincoli noti |
| Azione proposta | Conservare, spostare, consolidare, correggere o isolare |
| Rischi e dubbi | Problemi da risolvere o decisioni da approvare |

Non classificare basandoti soltanto sui nomi delle directory. Leggi i contenuti. Non unire o eliminare Skills simili senza verificare le differenze funzionali. Segnala eventuali Skills non classificabili invece di forzarle in categorie arbitrarie.

### 4.3 Verifica tecnica

Consulta la documentazione ufficiale aggiornata di Codex, Claude Code e Agent Skills. Verifica effettivamente struttura, manifest, schema dei marketplace, percorsi, naming, discovery delle Skills, installazione da repository privati, meccanismi di aggiornamento, scope e limitazioni dei client. Valuta altri agenti sulla base delle esigenze reali emerse dall'audit.

Distingui funzionalità documentate, funzionalità testate e ipotesi. Riporta link e data della verifica. Non inventare comandi o promettere aggiornamenti automatici se non supportati.

Riferimenti di partenza (verificare eventuali cambiamenti):

- https://agentskills.io/
- https://developers.openai.com/codex/
- https://code.claude.com/docs/en/plugins
- https://code.claude.com/docs/en/plugin-marketplaces
- https://github.com/vercel-labs/skills (alternativa opzionale)

## 5. Architettura target indicativa

Proponi un marketplace con più plugin, non un plugin monolitico. La struttura seguente è una base di discussione, non un vincolo da applicare prima dell'audit. Le categorie devono derivare dalle Skills reali.

```text
company-ai-marketplace/
├── .agents/
│   └── plugins/
│       └── marketplace.json          # Codex (verificare schema corrente)
├── .claude-plugin/
│   └── marketplace.json             # Claude Code
├── plugins/
│   ├── engineering/
│   │   ├── .codex-plugin/plugin.json
│   │   ├── .claude-plugin/plugin.json
│   │   └── skills/
│   │       └── <skill>/
│   │           ├── SKILL.md
│   │           ├── scripts/         # se necessari
│   │           ├── references/      # se necessari
│   │           └── assets/          # se necessari
│   ├── marketing/
│   │   ├── .codex-plugin/plugin.json
│   │   ├── .claude-plugin/plugin.json
│   │   └── skills/
│   └── company-core/                # solo se giustificato dall'audit
├── scripts/                         # tooling di manutenzione e compatibilità
├── docs/                            # installazione, aggiornamenti, migrazione
├── .github/
│   ├── workflows/                   # validazione, release se utile
│   └── CODEOWNERS                   # ownership, se applicabile
├── README.md
├── CONTRIBUTING.md
└── CHANGELOG.md                    # o changelog per plugin
```

Ogni plugin condivide la stessa directory delle Skills fra Codex e Claude Code, con manifest specifici per provider. Se i formati correnti richiedono un'organizzazione diversa, proponi quella corretta motivandola.

### Principi architetturali

- Single source of truth: una sola copia sorgente di ogni Skill. Eventuali copie generate o installate non sono sorgenti da modificare manualmente.
- Modularità: plugin coesi, installabili e versionabili indipendentemente; evita sia il monolite sia la frammentazione eccessiva.
- Portabilità: privilegia lo standard Agent Skills; isola eventuali adattamenti specifici del provider.
- Integrità: preserva riferimenti relativi, script, permessi di esecuzione, asset e dipendenze durante gli spostamenti.
- Semplicità: non introdurre server MCP, backend, portali web o nuovi framework salvo necessità dimostrata.
- Evita manifest duplicati incoerenti: valuta generazione deterministica da metadati condivisi oppure validazione automatica dei manifest mantenuti a mano.

## 6. Separazione aziendale, personale e di progetto

Distingui tre livelli: Skills aziendali condivise, Skills specifiche di progetto e Skills personali.

Raccomandazione di partenza: marketplace aziendale in repository privato dell'organizzazione; Skills personali in un repository o marketplace privato separato; Skills strettamente legate a un progetto nel repository del progetto, se appropriato.

Durante la Fase A confronta questa soluzione con eventuali alternative, considerando ownership, proprietà intellettuale, accessi e manutenzione. Proponi la destinazione precisa delle Skills personali senza spostarle o pubblicarle prima della mia decisione.

Un plugin separato **non è un confine di sicurezza**: chi può leggere un repository può normalmente leggere anche gli altri plugin presenti. Usa repository e permessi separati se serve isolamento effettivo. Considera anche la cronologia Git: rimuovere un file dalla versione corrente non lo elimina necessariamente dai commit precedenti. Segnala eventuali segreti o dati sensibili senza riprodurne i valori. Non riscrivere la cronologia senza autorizzazione specifica.

## 7. Distribuzione, installazione e aggiornamento

Definisci un flusso semplice per ciascun pubblico: prima installazione, selezione dei plugin, aggiornamento, disinstallazione e rollback. Documenta i comandi realmente supportati per Codex e Claude Code, includendo autenticazione per repository privati e prerequisiti.

- Privilegia marketplace e plugin nativi per i client che li supportano.
- Valuta il mantenimento dello script attuale come adattatore per agenti non compatibili con marketplace nativi, migrazione da installazioni legacy o sviluppo locale.
- Se proponi un nuovo script, deve essere idempotente, avere una modalità dry-run quando opportuno, evitare sovrascritture silenziose e non toccare Skills estranee al marketplace.
- Evita installazioni contemporanee della stessa Skill mediante copia legacy e plugin nativo: documenta come rilevare e gestire duplicati e conflitti.
- Valuta `npx skills` soltanto se apporta un vantaggio concreto di interoperabilità.
- Distingui aggiornamento del catalogo, aggiornamento del plugin e attivazione della nuova versione nel client. Verifica cosa è automatico e cosa richiede un comando, riavvio o configurazione amministrativa.
- Non presupporre che tutti gli utenti abbiano GitHub, terminale o un piano enterprise: valuta, se pertinente, le opzioni di distribuzione amministrativa e dichiarane i prerequisiti.

## 8. Versionamento, governance e automazione

Proponi una strategia SemVer per plugin, con una versione coerente tra manifest Codex e Claude Code. Definisci la sorgente autorevole delle versioni, il changelog, la gestione delle release e il comportamento dei client rispetto a branch, tag e revisioni. Un tag Git non garantisce di per sé che un client installi proprio quella versione.

Se opportuno, proponi una pipeline CI/CD incrementale:

1. Validazione dei file SKILL.md e del frontmatter secondo lo standard effettivamente applicabile.
2. Controllo di manifest, marketplace, percorsi, nomi, collisioni e riferimenti.
3. Controllo di integrità delle risorse e test degli script esistenti.
4. Verifica della sincronizzazione dei manifest e delle versioni.
5. Release e changelog automatizzati per i soli plugin modificati, se utile.

Proponi ownership per dominio tramite CODEOWNERS o strumenti equivalenti, senza inventare nomi di team o permessi. Documenta il processo di contribuzione e approvazione delle modifiche. Scegli strumenti coerenti con il repository esistente e non introdurre dipendenze ingiustificate. Eventuali automazioni con accesso remoto devono usare permessi minimi e non richiedere segreti nel codice.

## 9. Deliverable obbligatorio della Fase A

Presenta in chat un documento di proposta contenente:

1. Sintesi dello stato attuale, con evidenze e percorsi reali.
2. Inventario completo delle Skills, degli script e delle dipendenze.
3. Problemi rilevati, rischi, duplicati e incompatibilità.
4. Classificazione proposta e mappatura percorso attuale → percorso futuro per ogni Skill.
5. Albero della struttura target effettivamente consigliata.
6. Alternative architetturali considerate e motivazioni della scelta.
7. Strategia di separazione personale/aziendale e decisioni sulla visibilità.
8. Strategia per lo script legacy: mantenimento, adattamento, deprecazione o sostituzione, con motivazioni.
9. Strategia di installazione, aggiornamento, versionamento e rollback per ogni agente supportato.
10. Piano di migrazione ordinato, indicando file da creare, spostare, modificare o eventualmente rimuovere.
11. Piano di test, criteri di accettazione e limiti di verifica.
12. Decisioni aperte che richiedono il mio intervento e assunzioni esplicite.

Le proposte di eliminazione devono essere motivate e accompagnate da una strategia di recupero. Non fare modifiche per produrre il report: consegnalo in chat, salvo autorizzazione separata a salvarlo.

Termina esattamente con una richiesta di approvazione, ad esempio:

> Analisi completata. Non ho modificato il repository. Approvi l'architettura e il piano di migrazione proposti, oppure desideri apportare modifiche prima dell'implementazione?

**A questo punto interrompi l'esecuzione.**

## 10. Fase B — Implementazione dopo conferma

Solo dopo approvazione esplicita:

1. Ricontrolla lo stato del repository e concorda una base di recupero, senza sovrascrivere modifiche dell'utente.
2. Applica la struttura approvata con modifiche incrementali, preferendo spostamenti tracciabili e preservando i contenuti originali.
3. Aggiorna i riferimenti e verifica tutte le dipendenze delle Skills trasferite.
4. Crea i manifest dei plugin e i marketplace secondo gli schemi verificati.
5. Adatta gli script legacy secondo la strategia approvata.
6. Implementa validazione e automazione concordate.
7. Scrivi la documentazione di installazione, aggiornamento, migrazione, rollback e contribuzione.
8. Esegui i test in un ambiente isolato o con directory temporanee, evitando installazioni globali non autorizzate.
9. Rivedi il diff finale, verifica l'inventario iniziale e segnala eventuali divergenze dal piano.

Non cancellare indiscriminatamente file, non usare reset distruttivi e non fare push o pubblicazioni senza autorizzazione. Se un test richiede credenziali, installazioni globali o accesso a servizi non disponibili, segnala il blocco e fornisci istruzioni riproducibili per completarlo.

## 11. Criteri di accettazione e Definition of Done

La migrazione è completata quando:

- [ ] Tutte le Skills originali sono tracciate nell'inventario e preservate, oppure hanno una destinazione o esclusione esplicitamente approvata.
- [ ] Ogni plugin ha uno scopo chiaro e una singola sorgente per le proprie Skills.
- [ ] I marketplace e i manifest risultano validi secondo gli schemi dei client supportati.
- [ ] Le Skills mantengono risorse, riferimenti e dipendenze funzionanti.
- [ ] Installazione, discovery, aggiornamento e rimozione sono verificati in ambiente isolato, oppure chiaramente indicati come non verificati con motivazione e procedura di test.
- [ ] Gli script legacy sono gestiti senza perdita non approvata di funzionalità.
- [ ] La procedura di aggiornamento e rollback è documentata e non confonde release Git con aggiornamento effettivo del client.
- [ ] Le Skills personali o riservate non sono incluse nel marketplace aziendale senza approvazione.
- [ ] I controlli automatici concordati sono eseguibili e documentati.
- [ ] README e guide consentono a un nuovo utente di installare e mantenere i plugin senza conoscere l'architettura interna.
- [ ] Il diff finale non contiene modifiche estranee o distruttive.

La relazione finale deve distinguere attività completate, test passati, test non eseguiti, problemi residui, decisioni prese e operazioni ancora a carico del proprietario. Non dichiarare una compatibilità testata se è stata soltanto dedotta dalla documentazione.

## 12. Istruzione iniziale

Inizia esclusivamente dalla **Fase A — Analisi e proposta**. Analizza il repository reale e individua l'architettura più appropriata sulla base delle evidenze, non limitandoti a replicare l'albero indicativo di questo documento. Presenta la proposta completa e attendi la mia approvazione prima di modificare qualsiasi file.
