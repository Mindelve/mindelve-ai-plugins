# Passaggio dalle junction ai plugin

La vecchia installazione Windows collegava `.agents/skills/<nome>` a `~/.agents/skills/<nome>` per Codex e a `~/.claude/skills/<nome>` per Claude Code. Le directory delle Skill aziendali ora si trovano nei rispettivi plugin. Le junction esistenti possono quindi avere un target mancante.

1. Esamina i link attuali in PowerShell con `Get-ChildItem -Force ~/.agents/skills, ~/.claude/skills | Select-Object Name, LinkType, Target`. Conserva la lista dei link verso la vecchia sorgente se serve un ripristino.
2. Collauda il plugin desiderato in un profilo isolato con la [guida ai client](installation.md). Verifica almeno una Skill con i suoi riferimenti o script.
3. Nel profilo abituale, scollega solo le junction che puntano alla vecchia sorgente e corrispondono alle Skill che stai migrando. Usa Esplora file per eliminare il collegamento dopo averne verificato il target. Lascia intatte le directory reali, i link di altre sorgenti e la cartella Claude `synced`.
4. Installa il plugin nativo nel profilo abituale e riapri la sessione. Verifica che ci sia una sola installazione di ciascuna Skill. Se devi tornare al sistema precedente, rimuovi il plugin nativo e recupera sorgenti e script legacy dal commit iniziale `75e00a4`. Ristabilisci le junction dalla mappa del punto 1.

Gli script `link-skills.ps1` e `link-skills.cmd` si recuperano dal commit iniziale.

## Skill personali

`personal/skills/` conserva le Skill personali su questa macchina. La regola `/personal/` in `.gitignore` esclude la directory dai nuovi commit. Lo snapshot iniziale di Git conserva i vecchi percorsi e i relativi contenuti. Prima di ampliare l'accesso al repository, verifica che sia appropriato condividere anche la sua cronologia.
