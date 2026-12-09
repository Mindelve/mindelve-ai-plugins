# Provenienza delle Skill

[skills-lock.legacy.json](skills-lock.legacy.json) conserva i metadati della precedente installazione con Vercel Skills. Le versioni distribuibili sono quelle nei manifest dei plugin.

Alla migrazione, i 21 hash non vuoti delle Skill presenti coincidevano con la sorgente locale secondo l'algoritmo del lockfile v2. Le correzioni di packaging successive sono tracciate in [CHANGELOG.md](../CHANGELOG.md). La voce storica `archify` è ancora nel lockfile, senza una Skill corrispondente. La voce `find-skills` non ha un hash registrato ed è stata conservata nell'area personale.

| Skill aziendale assente dal lockfile | Provenienza da confermare |
|---|---|
| `notion-task-builder` | Presente nello snapshot iniziale |
| `product-marketing` | Presente nello snapshot iniziale |

`frontend-design` conserva la licenza Apache 2.0 inclusa nella propria directory. Il frontmatter di `diagram-design` e `ponytail` dichiara MIT. Prima di distribuire i pacchetti, verifica condizioni e attribuzioni per le revisioni e gli asset di terze parti in uso.

## Marketing 1.1.0

L'aggiornamento aggiunge 49 skill e aggiorna `copy-editing`, `copywriting`, `marketing-psychology` e `product-marketing`. `link-building` rimanda alle guide d'integrazione nell'upstream e `site-architecture` mostra il percorso di esempio come testo. I file aggiornati riportano le versioni delle singole skill nel frontmatter. Le fonti nei file di Marketing rimandano al progetto upstream, che pubblica il codice con licenza MIT. Restano da confermare il commit di origine dell'importazione e le altre differenze rispetto a quella revisione. [Sorgente upstream](https://github.com/coreyhaines31/marketingskills) · [Licenza upstream](https://github.com/coreyhaines31/marketingskills/blob/main/LICENSE)
