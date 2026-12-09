# Company AI Marketplace

Catalogo di plugin riutilizzabili in Codex e Claude Code. Ogni Skill ha una sola sorgente in `plugins/<plugin>/skills/<nome>/`. I due cataloghi puntano agli stessi pacchetti.

| README del plugin | Cosa include | Skill |
|---|---|---:|
| [Engineering](plugins/engineering/README.md) | Review, diagnosi, test, architettura, frontend design e handoff | 14 |
| [Marketing](plugins/marketing/README.md) | Strategia, contenuti, SEO, campagne, conversione, analytics e vendite | 54 |
| [Operations](plugins/operations/README.md) | Preparazione di attività per Notion | 1 |
| [Diagramming](plugins/diagramming/README.md) | Creazione, import ed export di diagrammi | 1 |
| [Design Taste Frontend](plugins/design-taste-frontend/README.md) | Art direction e ispezione in browser | 1 |
| [Impeccable](plugins/impeccable/README.md) | Progettazione e audit di interfacce tramite il motore Impeccable | 1 |

## Installazione in Claude Code

1. Apri **Impostazioni → Plugin** nell’app Claude. Se la voce si trova nella barra laterale, apri **Personalizza → Plugin**.
2. Seleziona **Aggiungi → Aggiungi marketplace → Aggiungi da un repository**.
3. Inserisci `Mindelve/mindelve-ai-plugins` oppure incolla l’[URL del repository GitHub](https://github.com/Mindelve/mindelve-ai-plugins), quindi fai clic su **Sincronizza**.
4. Nella scheda **Scopri** del marketplace, seleziona il plugin che ti interessa, per esempio `engineering`, e fai clic su **Installa** (o **Aggiungi**, a seconda della versione).
5. Apri una nuova sessione in **Code** con lo stesso account Claude. Per verificare Engineering, prova `/engineering:tdd`.

Se il repository è privato, assicurati di avere accesso in lettura su GitHub.

### Da una copia locale su Windows

Apri PowerShell nella cartella del repository che contiene `.claude-plugin/marketplace.json`. Con la CLI di Claude Code disponibile, esegui:

```powershell
claude plugin marketplace add (Get-Location).Path
claude plugin install engineering@company-ai-marketplace --scope user
```

Il primo comando registra il catalogo dalla cartella locale. Il secondo installa Engineering per il tuo utente. Per provare l’installazione, apri una nuova sessione di Claude Code e digita `/engineering:tdd`. Per installare un altro plugin, sostituisci `engineering` con il suo nome.

La schermata **Aggiungi connettore personalizzato** è riservata ai server MCP remoti.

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
