# Company AI Marketplace

Catalogo di plugin riutilizzabili in Codex e Claude Code. Ogni Skill ha una sola sorgente in `plugins/<plugin>/skills/<nome>/`. I due cataloghi puntano agli stessi pacchetti.

| Plugin | Cosa include |
|---|---|
| [Engineering](plugins/engineering/) | Review, diagnosi, test, architettura, frontend design e handoff |
| [Marketing](plugins/marketing/) | Brand discovery, contesto prodotto, copy e psicologia del marketing |
| [Operations](plugins/operations/) | Preparazione di attività per Notion |
| [Diagramming](plugins/diagramming/) | Creazione, import ed export di diagrammi |
| [Design Taste Frontend](plugins/design-taste-frontend/) | Art direction e ispezione in browser |
| [Impeccable](plugins/impeccable/) | Progettazione e audit di interfacce tramite il motore Impeccable |

## Installazione in Claude Code

1. Apri **Impostazioni → Plugin** nell’app Claude. Se la voce si trova nella barra laterale, apri **Personalizza → Plugin**.
2. Seleziona **Aggiungi → Aggiungi marketplace → Aggiungi da un repository**.
3. Inserisci `Mindelve/mindelve-ai-plugins` oppure incolla l’[URL del repository GitHub](https://github.com/Mindelve/mindelve-ai-plugins), quindi fai clic su **Sincronizza**.
4. Nella scheda **Scopri** del marketplace, seleziona il plugin che ti interessa, per esempio `engineering`, e fai clic su **Installa** (o **Aggiungi**, a seconda della versione).
5. Apri una nuova sessione in **Code** con lo stesso account Claude. Per verificare Engineering, prova `/engineering:tdd`.

Se il repository è privato, assicurati di avere accesso in lettura su GitHub.

## Installazione in VS Code

1. Nel pannello dell’estensione Claude Code in VS Code, digita `/plugins` per aprire **Manage Plugins**.
2. Nella terza scheda, **Marketplaces**, inserisci `Mindelve/mindelve-ai-plugins` nel campo di testo e fai clic su **Add**.
3. Torna alla scheda **Plugins**, cerca `engineering` e fai clic su **Install**.
4. Seleziona **Install for you** per usare Engineering in tutti i tuoi progetti. L’installazione rende disponibili tutte le Skill incluse nella versione installata del plugin. Per provare TDD, digita `/engineering:tdd` nel pannello di Claude Code.

## Documentazione

- [Installazione, aggiornamento e rollback](docs/installation.md)
- [Passaggio dalle junction ai plugin](docs/migration.md)
- [Contribuzione e validazione](CONTRIBUTING.md)
- [Provenienza delle Skill](docs/skill-provenance.md)
- [Changelog](CHANGELOG.md)

Le Skill personali si conservano localmente in `personal/skills/`, esclusa da Git.
