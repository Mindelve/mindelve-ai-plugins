# Provenienza delle Skill

[skills-lock.legacy.json](skills-lock.legacy.json) conserva i metadati della precedente installazione con Vercel Skills. Le versioni distribuibili sono quelle nei manifest dei plugin.

Alla migrazione, i 21 hash non vuoti delle Skill presenti coincidevano con la sorgente locale secondo l'algoritmo del lockfile v2. Le correzioni di packaging successive sono tracciate in [CHANGELOG.md](../CHANGELOG.md). La voce storica `archify` è ancora nel lockfile, senza una Skill corrispondente. La voce `find-skills` non ha un hash registrato ed è stata conservata nell'area personale.

| Skill aziendale assente dal lockfile | Provenienza da confermare |
|---|---|
| `notion-task-builder` | Presente nello snapshot iniziale |
| `product-marketing` | Presente nello snapshot iniziale |

`frontend-design` conserva la licenza Apache 2.0 inclusa nella propria directory. Il frontmatter di `diagram-design` e `ponytail` dichiara MIT. Prima di distribuire i pacchetti, verifica condizioni e attribuzioni per le revisioni e gli asset di terze parti in uso.
