# Installazione, aggiornamento e rollback

Usa una versione del client con supporto ai marketplace di plugin. Per un repository privato serve un clone URL accessibile in lettura. Configura SSH o il credential helper HTTPS prima della registrazione e tieni le credenziali fuori dai manifest.

`URL_GIT` indica la sorgente approvata. Il suffisso `@company-ai-marketplace` viene dal nome dichiarato nei cataloghi. Sostituisci `engineering` con l'identificativo del plugin che vuoi usare.

## Codex

```sh
codex plugin marketplace add URL_GIT
codex plugin add engineering@company-ai-marketplace
codex plugin list --json
```

In una nuova sessione, apri `/skills` o usa `$` per selezionare una Skill. Per un checkout locale, usa il percorso della root al posto di `URL_GIT`. Un progetto fidato può controllare l'abilitazione del plugin con `.codex/config.toml`.

Per aggiornare un catalogo Git e il plugin installato:

```sh
codex plugin marketplace upgrade company-ai-marketplace
codex plugin add engineering@company-ai-marketplace
codex plugin list --json
```

Verifica la versione in una nuova sessione. Se il desktop mantiene il contenuto precedente, riavvia l'app. Per rimuovere il plugin usa `codex plugin remove engineering@company-ai-marketplace`. [Comandi Codex](https://learn.chatgpt.com/docs/developer-commands#codex-plugin) · [Packaging OpenAI](https://developers.openai.com/plugins/build/plugins#marketplace-metadata)

## Claude Code

```sh
claude plugin marketplace add URL_GIT
claude plugin install engineering@company-ai-marketplace --scope user
claude plugin details engineering
```

Per la registrazione locale usa il percorso della root al posto di `URL_GIT`. `--scope user` installa per l'utente. Usa `project` per impostazioni condivise dal progetto o `local` per impostazioni personali limitate al progetto. In una sessione, `/engineering:tdd` invoca la Skill TDD. Il menu `/plugin` è l'alternativa interattiva.

```sh
claude plugin marketplace update company-ai-marketplace
claude plugin update engineering@company-ai-marketplace --scope user
```

Esegui `/reload-plugins` in sessione o avvia Claude Code di nuovo. L'aggiornamento automatico dei marketplace personalizzati è una scelta dell'utente o dell'amministratore. Per rimuovere il plugin usa `claude plugin uninstall engineering@company-ai-marketplace --scope user`, con lo scope di installazione. [Comandi Claude Code](https://code.claude.com/docs/en/plugins/cli-reference) · [Accesso privato e aggiornamenti](https://code.claude.com/docs/en/plugins/host-marketplace)

## Recuperare una versione

Per ripristinare un singolo plugin sul catalogo stabile, ripubblica il contenuto noto con una nuova versione patch e segui la procedura di aggiornamento. Per provare uno snapshot precedente separatamente, registra il catalogo in un profilo di test con `codex plugin marketplace add URL_GIT --ref TAG` o `claude plugin marketplace add "URL_GIT#TAG"`. Installalo da quella sorgente e verifica la versione.

I plugin in questo repository usano percorsi relativi alla root del catalogo. Il tag usato per la registrazione seleziona la revisione di tutti i plugin contenuti nel catalogo.

## Runtime facoltativi

| Plugin | Funzioni che richiedono un runtime |
|---|---|
| Engineering | Il template interattivo di diagnosi usa Bash. Review e analisi di architettura possono richiedere Git e subagenti. |
| Diagramming | Gli importatori e gli strumenti di export usano Python. PNG e PDF richiedono anche Playwright con Chromium. |
| Design Taste Frontend | L'ispezione del browser usa Node 22+ e Chrome, Edge o Chromium. La ricerca di immagini usa la rete. |
| Impeccable | I launcher richiedono il motore compatibile. Usano il binario locale oppure recuperano la versione richiesta con verifica SHA-256. Gli hook sono facoltativi. |
