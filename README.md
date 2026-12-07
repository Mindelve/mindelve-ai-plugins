# Skills condivise — Claude Code + Codex

Unica sorgente: **`.agents/skills/`** (questa cartella).
Claude Code e Codex le leggono tramite *directory junction* create da `link-skills.ps1`.

```
~/.claude/skills/<skill>  ──junction──►  Documents/skills/.agents/skills/<skill>   (Claude Code)
~/.agents/skills/<skill>  ──junction──►  Documents/skills/.agents/skills/<skill>   (Codex)
```

## Comandi rapidi

| Cosa | Come |
|---|---|
| Modificare una skill | Modifica `.agents/skills/<skill>/SKILL.md` e salva. Non serve altro |
| Aggiungere / rimuovere una skill | Crea o elimina la cartella in `.agents/skills/`, poi lancia lo script |
| Installare da GitHub | `npx skills add <owner/repo>`, poi lancia lo script |
| Aggiornare le skill installate | `npx skills update`, poi lancia lo script |
| Lanciare lo script | **Doppio clic su `link-skills.cmd`**, oppure `powershell -ExecutionPolicy Bypass -File .\link-skills.ps1` |
| Vedere i link | `Get-ChildItem ~\.claude\skills, ~\.agents\skills \| ft Name,LinkType,Target` |

Dopo aver aggiunto o rimosso una skill, **riavvia la sessione** di Claude Code o Codex.

## Struttura di una skill

```
.agents/skills/
  nome-skill/
    SKILL.md        # obbligatorio
    ...             # script, riferimenti, asset (opzionali)
```

`SKILL.md` deve iniziare con il frontmatter:

```markdown
---
name: nome-skill
description: Cosa fa e quando usarla (è il testo che decide quando si attiva).
---

# Istruzioni...
```

Il `name` deve coincidere con il nome della cartella.

## Cosa fa `link-skills.ps1`

- Per ogni cartella con `SKILL.md` crea la junction in `~/.claude/skills` e `~/.agents/skills`.
- Se il link esiste già ed è corretto, non fa nulla. Puoi rilanciarlo quando vuoi.
- Rimuove i link che puntano a skill non più presenti qui.
- Se trova una **cartella reale** con lo stesso nome **non la sovrascrive** e mostra un avviso.
- Non tocca le altre cartelle: `~/.claude/skills/synced` (sync di claude.ai) e `~/.codex/skills/.system` (skill integrate di Codex).

## ⚠️ Da ricordare

- **Modifica sempre qui**, mai dentro `~/.claude/skills` o `~/.agents/skills`: quelle cartelle sono solo link.
- **Per eliminare un link a mano** usa `rmdir <percorso>` o Esplora risorse.
  **Mai `Remove-Item -Recurse`** su una junction: in PowerShell 5.1 può cancellare i file della sorgente.
- **Non usare `~/.codex/skills`** per le skill personali: è il vecchio percorso di Codex, e averle in entrambe le cartelle crea doppioni.
- Se apri Codex **dentro questa cartella**, vede le skill due volte (progetto + utente). Da qualsiasi altra cartella è tutto normale.
- `ln -s` di Git Bash su Windows **copia** invece di collegare: usa sempre lo script.
