# Contribuire al marketplace

1. Modifica la sorgente in `plugins/<plugin>/skills/<nome>/`. Conserva risorse ed esempi accanto al relativo `SKILL.md`. Risolvi le risorse del pacchetto dalla Skill e i file dell'utente dalla directory del suo progetto.
2. Aggiorna `version` in `.codex-plugin/plugin.json` e riporta il valore in `.claude-plugin/plugin.json`. Usa SemVer per il plugin. Una patch corregge un comportamento esistente, una minor aggiunge funzionalità compatibili e una major segnala cambi incompatibili.
3. Registra la modifica nel [changelog](CHANGELOG.md). Per una nuova Skill o una revisione upstream, registra fonte, revisione, licenza e modifiche locali nella [provenienza](docs/skill-provenance.md).
4. Esegui i controlli locali. Per una modifica al packaging o alle invocazioni, verifica anche il plugin installato in un profilo di test di ciascun client.
5. Apri una pull request indicando plugin e test effettuati. La review va ai responsabili del dominio. Aggiungi `CODEOWNERS` quando proprietari e accessi GitHub sono definiti.

## Validazione

Da un ambiente Python 3.12 o successivo, preferibilmente virtuale:

```sh
python -m pip install -r scripts/requirements.txt
python scripts/validate-marketplace.py
```

Il controllo verifica cataloghi, parità dei manifest, frontmatter e metadati Codex, nomi delle Skill e link relativi dichiarati nei `SKILL.md`. Riconosce `disable-model-invocation` e `argument-hint` come estensioni Claude, conservando la politica equivalente di invocazione nei metadati Codex.

Per Claude Code esegui `claude plugin validate .` e `claude plugin validate ./plugins/<plugin>`. Per Codex verifica discovery, versione e risorse installando il plugin in un profilo di test. Prova gli script con i runtime indicati nelle rispettive Skill.

## Release

Aggiorna solo le versioni dei plugin modificati. Tag per plugin come `engineering-v1.0.1` identificano la revisione sorgente della release. Un tag come `marketplace-v1.0.1` identifica uno snapshot completo del catalogo. La disponibilità per gli utenti dipende dalla revisione configurata come sorgente del catalogo.
