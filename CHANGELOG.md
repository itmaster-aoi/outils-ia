# Journal des changements

## 2026-12-07.2 (plugin 2026.12.07.2)

Liste blanche : `pecanpy` remplace `node2vec`. Les versions de `node2vec` compatibles avec gensim 4 (0.4.4 à 0.5.0) exigent `numpy<2.0.0` ; `pecanpy` 2.0.9 accepte numpy 2. `trimap` reste inscrit mais ne s'installe pas : sa dépendance `annoy` n'a pas de roue pour Windows et demande un compilateur C++.

## 2026-12-07.1 (plugin 2026.12.07.1)

Liste blanche : 16 noms d'import sont acceptés, pour le projet `atlas_algo` (atlas des algorithmes) : `scipy`, `umap`, `openTSNE`, `leidenalg`, `igraph`, `array_api_strict`, `pytest`, `faiss`, `ot`, `pydiffmap`, `minisom`, `pynndescent`, `pacmap`, `trimap`, `node2vec`, `gensim`. Ils servent dans le `.venv` du projet, pas dans le Python AOI : `python-libs` ne change pas. Licences à noter : `leidenalg` (GPL-3.0), `igraph` (GPL-2.0), `gensim` (LGPL-2.1). Les versions exactes et l'audit de vulnérabilités restent à écrire dans `VERSIONS.md` du projet.

## 2026-12-03.4 (plugin 2026.12.03.4)

Librairies du Python AOI : `python-libs.json` est de nouveau lisible. Un saut de ligne coupait l'URL de `fastapi`, et `archives_aoi.py` affichait `ÉCHEC : fiche illisible python-libs.json`. Le contenu de la fiche ne change pas.

## 2026-12-03.3 (plugin 2026.12.03.3)

Rhino : l'add-in `rhinomcp` s'installe dès Rhino 8.0. La limite 8.32 bloquait `upgrader-outils.cmd` sur les postes moins à jour.

## 2026-12-03.2 (plugin 2026.12.03.2)

Liste blanche : `fastapi` et `uvicorn` sont acceptés, pour le serveur du projet `bookings`. Dossier de validation : `bookings\VALIDATION-LIBRAIRIES.md` (2026-12-03).

Librairies du Python AOI : `python-libs` passe à la version `2026-12-03`. Deux roues nouvelles : `fastapi` 0.165.0 (demandée) et `annotated-doc` 0.0.7 (dépendance de `fastapi`). `uvicorn` 0.54.0, déjà présent comme dépendance de `mcp`, devient une librairie demandée. Aucun extra `[standard]`. La base OSV ne donne aucune vulnérabilité connue pour ces versions au 2026-12-03.

## 2026-12-03.1 (plugin 2026.12.03.1)

memo : nouvel argument `/aoi:memo security [dossier]`, audit de sécurité d'un dossier de code selon le socle de tests et de sécurité de l'atelier (v1.3.1). Sans dossier, la commande audite le dossier de travail de la session. Procédure dans `skills/memo/audit-securite.md` : garde-fous, inventaire, niveau choisi par les critères N1 et déclaré, relecture adverse, auto-attaque de niveau 1, tri, porte de publication, rapport et bilan avec l'accord de l'utilisateur. Le socle est lu dans le cerveau local (copie du paquet `socle-securite`), sinon dans kg-coding. Aucune signature de l'IT : la commande ne lance jamais un red-teaming de niveau 2 ou 3, elle le note comme point ouvert.

Deux nouveaux agents :
- `aoi:relecteur-securite` : relecture adverse et contresignature des rejets de failles critiques ou hautes. Outils : Read, Grep, Glob.
- `aoi:attaquant-n1` : auto-attaque de niveau 1 sur une copie du dossier dans `%TEMP%`. Outils : Read, Grep, Glob, Bash. Sans MCP, Write ni Edit : le crochet miroir memo ne se déclenche pas.

Corrections après la relecture adverse du 2026-12-03 (10 failles, dont 1 critique : l'attaquant exécute le code audité par Bash, sans bac à sable) :
- chemin local `C:\` seulement, et aucun lien dans le dossier ni dans ses parents ;
- copie de travail par `robocopy /XJ` (sans liens ni jonctions), avec exclusion des fichiers de secrets ; toute la suite travaille sur la copie ;
- exécution du code audité sur la copie seulement, avec un environnement détourné (`USERPROFILE`, `HOME`, `APPDATA`, `CORTEXDB_PATH`), après l'accord de l'utilisateur ;
- contrôle des cerveaux et des mémoires après l'attaque ;
- 120 s au plus par commande, rien en arrière-plan ; sorties du code gardées dans `essais\` ;
- version du socle contrôlée (1.3.1 ou suivante) ; dépôt public : rapport hors du dépôt ; suppression de la copie proposée.
Risque restant, écrit dans le modèle de menace : un chemin écrit en dur dans le code audité n'est pas détourné.

Commandes données à l'IT : nouveau dossier `deploiement/commandes/`, un fichier par commande (PowerShell 5.1, poste IT). `tests/test_commandes_porteur.py` contrôle chaque fichier : 70 caractères au plus par ligne, suite par l'accent grave, pas de `cd`, `git -C` avec un chemin absolu qui existe, `gh` avec le compte `itmaster-aoi`. Ses tests aval lui donnent des commandes fausses. Le crochet `.githooks/pre-push` lance ce test avant chaque poussée ; `activer-pre-push.txt` l'active. Chaque commande a sa copie dans kg-coding, `reference:deployment:command-<nom>`.

Tests : nouveau `tests/test_audit_securite.py` (en-têtes des agents, outils permis, points d'arrêt, renvoi de la skill memo, corrections de la relecture, aucun crochet du plugin ne vise un outil des deux agents).

## 2026-12-01.1 (plugin 2026.12.01.1)

Serveur MCP `cortexdb` 2.179.0 (avant : 2.170.0). Binaire `cortexdb-mcp-windows-amd64.exe` de `liliang-cn/cortexdb` `v2.179.0`, empreinte conforme au `.sha256` publié, livré par l'archive `cortexdb-server-2.179.0`. Les commandes `/aoi:recall` et `/aoi:remember` et la licence sont inchangées chez l'auteur depuis 2.170.0. Changements de l'auteur qui touchent l'atelier : en mode lexical, rien ; avec un service de vecteurs, la recherche `auto` parcourt le graphe depuis les résultats vectoriels (2.173.0, 2.174.0) ; `knowledge_search` garde les documents qu'un filtre de métadonnées admet (2.179.0) ; une commande `cortexdb` en ligne de commande existe (2.171.0), le plugin ne la livre pas. Aucun changement incompatible annoncé. Voir `VERSIONS.md`.

Tests : `test_dossiers_aoi.py` lit la version du serveur dans `cortexdb-server-aoi.json`, comme `lancer.py`, au lieu de la fixer en dur.

## 2026-11-30.1 (plugin 2026.11.30.1)

Le serveur MCP `governance` revient dans `plugins/aoi/.mcp.json` : type `http`, adresse `https://th.governance.news/mcp`, en-tête `Authorization: Bearer ${GOVERNANCE_TOKEN}`. La clé de la passerelle n'est pas dans le dépôt : chaque poste la donne par la variable d'environnement `GOVERNANCE_TOKEN`. Sans cette variable, la passerelle répond `401`, comme en 2026.11.26.2. Ce service est externe à l'atelier : les données que Claude lui envoie quittent le poste.

Bilan de démarrage plus court : il n'affiche plus la liste des serveurs ni la version et le dossier du Python AOI. Exemple : `Outils IA, v2026.11.30.1 : vos librairies sont à jour`. Si le Python AOI manque, une ligne `ATTENTION` le dit.

## 2026-11-26.4 (plugin 2026.11.26.4)

memo : nouveau crochet `UserPromptSubmit`, `convention.py rappel`. Pour une question (`?`) ou un message qui contient un mot comme « notre », « règle », « décision », « stratégie », « politique », « convention », « sécurité », « procédure » ou « pourquoi », il demande à Claude de chercher dans CortexDB avant de répondre (`knowledge_search`, puis `memory_search` avec les 3 filtres du compartiment). Il ne fait rien pour une commande `/…`. Le texte du message n'est pas recopié. Une erreur ne bloque jamais le message. `MEMO_RAPPEL=0` désactive le crochet. Raison : le 26.11.2026, une question sur la stratégie de sécurité a reçu une réponse tirée du dépôt seul, alors que la référence était dans le cerveau. Skill `cortexdb` version 5 : description élargie et section « Chercher avant de répondre ».

## 2026-11-26.2 (plugin 2026.11.26.2)

Le serveur MCP `governance` est retiré de `plugins/aoi/.mcp.json` et de `VERSIONS.md`. La passerelle `th.governance.news` demande une clé : `/mcp` répond `401` (`a key issued by the gateway is required`), et le cerveau `kg-governance` est servi seulement par `/mcp`. Claude Code tentait alors une inscription OAuth, que la passerelle refuse (`unknown brain "/register"`). Aucun autre changement.

## 2026-11-26.1 (plugin 2026.11.26.1)

Nouveau serveur MCP `governance` dans `plugins/aoi/.mcp.json` : serveur distant, type `http`, adresse `https://th.governance.news/mcp`, sans jeton. Ce service est externe à l'atelier : les données que Claude lui envoie quittent le poste. Le plugin ne contient aucun code pour ce serveur. Voir `VERSIONS.md`.

## 2026-11-24.6 (plugin 2026.11.24.6)

Serveur MCP `cortexdb` 2.170.0 (avant : 2.139.1). Binaire `cortexdb-mcp-windows-amd64.exe` de `liliang-cn/cortexdb` `v2.170.0`, empreinte conforme au `.sha256` publié, livré par l'archive `cortexdb-server-2.170.0`. Les commandes `/aoi:recall` et `/aoi:remember` sont reprises de la même version, avec une phrase sur le compartiment des mémoires. Voir `VERSIONS.md`.

memo, convention version 3 : toutes les mémoires vont dans un seul compartiment, `scope=user`, `user_id` = login Windows, `namespace=assistant`. Le serveur cherche une mémoire dans un seul compartiment, et une recherche sans filtre lit `memory:global:default` : elle ne trouvait donc rien. Le crochet `PreToolUse` refuse maintenant `memory_save`, `memory_search`, `knowledge_memory_recall` et `knowledge_memory_build_context_pack` sans ces 3 filtres, et donne les valeurs. `convention.py analyser` propose de déplacer une mémoire d'un autre compartiment (action `renommer`, même identifiant), et `migrer` la déplace. La skill `cortexdb` (version 4) et la skill `memo` donnent la règle. La version 2.170.0 du serveur ne change pas ce comportement : le correctif est dans le plugin.

## 2026-11-24.5 (plugin 2026.11.24.5)

memo : après une migration réussie, une seconde passe de `convention.py migrer --simuler` donne `Écritures : 0`. Une ligne `renommer` qui garde son identifiant, et dont le texte, les métadonnées et l'auteur sont déjà égaux à la base, compte dans « déjà faits ». Avant, elle était toujours réécrite, sans effet sur les données. Aucun autre changement.

## 2026-11-24.4 (plugin 2026.11.24.4)

memo : `/aoi:memo` lancé sans demande précise propose 3 choix : écrire un élément, ingérer une mémoire dossier, analyser ou migrer un cerveau. L'agent `aoi:memo-cerveau` devient `aoi:memo-analyse`. `/aoi:memo-importer tout` demande une confirmation avant de lancer la liste, puis montre la liste avant d'ingérer. Aucun autre changement.

## 2026-11-24.3 (plugin 2026.11.24.3)

Tous les composants de memo portent le nom memo : skill `/aoi:memo` (au lieu de `/aoi:convention`), commandes `/aoi:memo-bilan` et `/aoi:memo-importer` (au lieu de `/aoi:importer-memoire`), agent `aoi:memo-cerveau` (au lieu de `aoi:convention-cortexdb`). Aucun autre changement.

## 2026-11-24.2 (plugin 2026.11.24.2)

memo fait maintenant partie du plugin `aoi`. Le plugin séparé `memo` de l'étiquette `2026-11-24.1`, jamais activé, est retiré du catalogue : `maj.py` met à jour seulement `aoi@aoi`, et un plugin séparé n'aurait jamais été mis à jour sur les postes. Nouveaux noms : skill `/aoi:convention`, commandes `/aoi:memo-bilan` et `/aoi:importer-memoire`, agent `aoi:convention-cortexdb` (premier dossier `agents/` du plugin). Script `plugins/aoi/memo/convention.py`. Deux crochets s'ajoutent au crochet de démarrage dans `hooks/hooks.json` : `PreToolUse` (contrôle des écritures CortexDB) et `PostToolUse` (miroir de la mémoire Claude Code). Rien à ajouter dans `enabledPlugins` : seule l'étiquette du catalogue change dans les réglages gérés. Voir `plugins/aoi/memo/LISEZMOI.md`.

## 2026-11-24.1 (plugin aoi 2026.11.24.1, plugin memo 2026.11.24.8)

Nouveau plugin `memo` dans le catalogue : la convention de nommage commune des cerveaux CortexDB de l'atelier. Identifiant `<nature>:<theme>:<sujet>`, métadonnées `nature`, `theme`, `status`, `date` pour une nature datée et `produit_par`, auteur = login Windows normalisé. Un crochet `PreToolUse` refuse une écriture CortexDB hors convention et donne la correction. Un crochet `PostToolUse` recopie chaque fichier de la mémoire Claude Code dans le cerveau local (phase de transition, double écriture). Skill `/memo:convention`, commandes `/memo:bilan` et `/memo:importer-memoire`, agent `memo:convention-cortexdb` (analyse d'un cerveau, table de renommage, migration préparée ; la migration finale reste un geste de l'utilisateur). Script `plugins/memo/convention/convention.py` en bibliothèque standard, lancé avec le Python AOI. Le plugin s'active par `"memo@aoi": true` dans les réglages gérés. Voir `plugins/memo/LISEZMOI.md` et `plugins/memo/CHANGELOG.md`.

Plugin `aoi` : skill `cortexdb` version 3. Les identifiants et les métadonnées suivent la convention du plugin `memo` ; la migration d'un cerveau par `convention.py migrer`, lancée par l'utilisateur, est la seule exception à la règle « pas de `cortexdb-mcp.exe` en ligne de commande ».

## 2026-11-17.2 (plugin 2026.11.17.2)

Serveur MCP `photoshop` : Claude pilote Adobe Photoshop par un plugin UXP. Le serveur a 4 outils (`status`, `snapshot`, `batch`, `execute_script`) et 27 commandes de lot, en pixels. Un lot forme une seule étape d'historique. Il tourne avec le Python AOI, sans `-I -S` et sans dossier `libs/`, comme les serveurs `indesign` et `illustrator`. La mise à jour pose le plugin UXP « Claude MCP Photoshop » par l'installateur d'Adobe, si Photoshop est installé sur le compte. Nouvelle fiche `mcp/photoshop/addin.json`, forme `uxp` ; `maj.py` ne change pas. Le mode développeur de Photoshop n'est pas nécessaire. Le panneau se connecte seulement après un clic sur « Connecter ». `execute_script` exécute du JavaScript UXP ; il reste fermé tant que la case du panneau n'est pas cochée. Origine : `lfoletti/photoshop-mcp` `v0.1.0`, licence MIT. Vérifié avec Photoshop 28.0. Voir `mcp/photoshop/README.md` et `VERSIONS.md`.

## 2026-11-17.1 (plugin 2026.11.17.1)

Serveur MCP `illustrator` : Claude pilote Adobe Illustrator par un panneau CEP. Le serveur a 4 outils (`status`, `snapshot`, `batch`, `execute_script`) et 26 commandes de lot. Il tourne avec le Python AOI, sans `-I -S` et sans dossier `libs/`, comme le serveur `indesign`. Le panneau « Claude MCP » est signé : aucun réglage du poste n'est nécessaire. La mise à jour le copie dans `%APPDATA%\Adobe\CEP\extensions`, si Illustrator 2026 a déjà été lancé sur le compte. Nouvelle fiche `mcp/illustrator/addin.json`, forme `source` ; `maj.py` ne change pas. Le panneau se connecte seulement après un clic sur « Connecter ». Origine : `lfoletti/illustrator-mcp` `v0.1.0`, licence MIT. Vérifié avec Illustrator 30.8.2. Voir `mcp/illustrator/README.md` et `VERSIONS.md`.

## 2026-11-16.3 (plugin 2026.11.16.3)

La mise à jour affiche le détail du plugin installé, une ligne par composant : chaque serveur MCP avec sa version, chaque skill, chaque commande et chaque style de sortie, avec son état (« nouveau », « mis à jour », « inchangé », « retiré »). Les étapes suivantes ont un titre : add-ins des applications de ce compte, puis contrôle des imports, Python AOI et Node AOI. Cet affichage ne change pas le résultat de la mise à jour.

## 2026-11-16.2 (plugin 2026.11.16.2)

Le plugin UXP d'InDesign est posé par la mise à jour. `maj.py` reconnaît une nouvelle forme de fiche d'add-in, `uxp` : il lance l'installateur de plugins d'Adobe avec les droits de l'utilisateur, sans élévation. Cette étape ne bloque jamais la mise à jour : un échec est affiché en clair (« ÉCHEC NON BLOQUANT ») et la pose est retentée à la mise à jour suivante. Nouvelle fiche `mcp/indesign/addin.json`. `addin/installer.cmd` reste comme pose à la main. Le serveur `indesign` cite maintenant son origine publiée, `lfoletti/indesign-mcp` `v0.1.0`, et reprend sa licence MIT.

## 2026-11-16.1 (plugin 2026.11.16.1)

Serveur MCP `indesign` : Claude pilote Adobe InDesign par un plugin UXP. Le serveur a 4 outils (`status`, `snapshot`, `batch`, `execute_script`). Il tourne avec le Python AOI, sans `-I -S` et sans dossier `libs/`. Le plugin UXP « Claude MCP » n'est pas posé par la mise à jour : chaque utilisateur lance une fois `mcp/indesign/addin/installer.cmd`, sans droits administrateur. Vérifié avec InDesign 21.6. Voir `mcp/indesign/README.md` et `VERSIONS.md`.

## 2026-11-12.3 (plugin 2026.11.12.3)

Version initiale du dépôt de travail. Contenu : plugin `aoi` avec les serveurs MCP rhino, revit, keyshot, autocad et cortexdb, les skills adhd, cortexdb, d5-lite-rhino et graphify, les commandes `/aoi:remember` et `/aoi:recall`, et le style de sortie `aoi:ste`. Les versions des composants sont dans `VERSIONS.md`.
