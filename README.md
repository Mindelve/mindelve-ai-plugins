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

- [Installazione, aggiornamento e rollback](docs/installation.md)
- [Passaggio dalle junction ai plugin](docs/migration.md)
- [Contribuzione e validazione](CONTRIBUTING.md)
- [Provenienza delle Skill](docs/skill-provenance.md)
- [Changelog](CHANGELOG.md)

Le Skill personali si conservano localmente in `personal/skills/`, esclusa da Git.
