<h1 align="center">Postulez à des milliers d'offres tech avec votre agent</h1>

<p align="center">La data, le ML et l'IA en premier, Paris et le remote en premier. Laissez votre agent postuler pour vous. Gratuit.</p>

<p align="center"><a href="https://french-top-tech-companies.vercel.app/fr/">french-top-tech-companies.vercel.app</a> · <b>🇫🇷</b> / <a href="./README.en.md">🇬🇧</a></p>

<p align="center"><a href="https://github.com/Sathapana/french-top-tech-companies/actions/workflows/ci.yml"><img alt="Tests" src="https://github.com/Sathapana/french-top-tech-companies/actions/workflows/ci.yml/badge.svg?branch=main"></a> <a href="LICENSE"><img alt="Licence MIT" src="https://img.shields.io/badge/license-MIT-0000f2?style=flat"></a> <a href="https://github.com/Sathapana/french-top-tech-companies/commits/main"><img alt="Dernier commit" src="https://img.shields.io/github/last-commit/Sathapana/french-top-tech-companies?style=flat&color=0000f2"></a></p>

## Connectez-le

Collez ce lien dans le chat de votre agent : il se connecte tout seul.

```text
https://french-top-tech-companies.vercel.app/mcp
```

Sans inscription, sans clé, rien à installer. Ça marche avec tout agent qui prend en charge MCP : Claude Code, Codex, Cursor, Hermes, Grok, Instinct et les autres.

## Comment ça marche

Votre agent fait le travail, vous décidez.

1. **Connectez-le.** Un lien dans votre agent. Sans inscription, sans clé, rien à installer.
2. **Demandez des offres.** « Data scientist à Paris ou en remote ». Il cherche parmi les offres du jour, Paris et remote en premier.
3. **Postulez avec votre accord.** Il remplit le formulaire à partir de votre CV, vous demande ce qu'il ne sait pas et n'envoie qu'une fois que vous validez.

Pour qu'il postule bien, donnez-lui une fois votre CV, où et comment vous voulez travailler, vos prétentions salariales et votre autorisation de travail. Ensuite, une phrase suffit :

> Postule à 5 offres de machine learning engineer à Paris.

> Trouve des postes de data scientist en remote ouverts à la France qui mentionnent PyTorch et les LLM.

## Questions

<details>
<summary>C'est gratuit ?</summary>

Oui. Ni inscription, ni clé, rien à installer : c'est un lien que vous ajoutez à votre agent.
</details>

<details>
<summary>Pour quels métiers ?</summary>

La data, le machine learning et l'IA en premier, et tous les autres postes ouverts : ingénierie, produit, design, ventes, marketing et le reste.
</details>

<details>
<summary>Quelles entreprises ?</summary>

Une liste choisie à la main dans [data/companies.json](data/companies.json) : start-up d'IA, tech parisienne, grands groupes de la santé, de l'énergie, des matériaux, de la finance et du conseil, et les bureaux français des géants de la tech. Plus les employeurs dont le site carrières publie des postes techniques ouverts à la France ou à l'Europe. Une entreprise manque ? Ouvrez une [issue](../../issues/new/choose).
</details>

<details>
<summary>D'où viennent les offres ?</summary>

Des sites carrières des entreprises elles-mêmes, lus chaque jour : postes à Paris et en France, ou en remote ouverts à la France ou à l'Europe. Sans lieu précisé, Paris (Île-de-France) et le remote passent en premier. Les offres déjà vues ou auxquelles vous avez postulé ne reviennent pas.
</details>

<details>
<summary>Et les salaires ?</summary>

Pas encore. Cette édition commence par les offres ; les salaires déclarés pour la France sur Levels.fyi viendront ensuite, avec les mêmes règles que le projet d'origine (un chiffre seulement à partir de 5 personnes, arrondi à 1 000 €). D'ici là, les outils de salaires sont désactivés.
</details>

<details>
<summary>Envoie-t-il des candidatures sans me demander ?</summary>

Non. Il vous montre la candidature complète et ne l'envoie que si vous dites oui. Les consentements RGPD, c'est à vous de les donner.
</details>

<details>
<summary>Invente-t-il des réponses ?</summary>

Non. Il remplit avec ce que dit votre CV et vous demande le reste, en un seul message. Les questions d'opinion, c'est à vous d'y répondre.
</details>

<details>
<summary>Quelles données sont conservées ?</summary>

Aucune. Votre CV, vos réponses et vos candidatures restent dans votre agent, dans sa mémoire ou dans un fichier comme `~/job-search.md`. Chaque appel n'est compté que comme une statistique anonyme.
</details>

<details>
<summary>Et si mon agent n'a pas de navigateur ?</summary>

Il en prépare un au moment d'envoyer et le fait tourner en arrière-plan, sans fenêtre. S'il n'y arrive pas, il vous donne le lien et les réponses pour envoyer vous-même. Si un formulaire demande un CAPTCHA, il vous passe la page. Si une entreprise envoie un code par e-mail, il le lit dans votre boîte si vous la connectez, sinon il vous le demande.
</details>

## Pour les développeurs

<details>
<summary>Outils MCP</summary>

Le serveur s'appelle `tech-pay-france`. Votre agent choisit l'outil, vous n'avez pas à le nommer.

- `find_jobs` cherche dans les offres du jour par texte, métier, région, mode de travail, niveau, années d'expérience, entreprise et salaire minimum. Les régions sont les régions françaises (`IDF`, `ARA`, `OCC`...) ou leur nom, une ville (Paris, Lyon, Toulouse), `France` ou `remote`. Sans région, Paris et le remote ouvert à la France passent en premier, puis le remote en Europe, puis le reste de la France ; `location_match` dit lequel.
  Exigez deux technologies avec `must_have: ["python", "pytorch"]`. Classez vos préférences avec `nice_to_have`, excluez des employeurs ou des mots-clés, et filtrez par langue, ancienneté de l'offre, contrat (CDI, CDD, stage ou alternance, freelance), temps de travail, sponsoring de visa et jours au bureau.
- `match_jobs` liste les compétences que chaque offre mentionne et celles qu'elle omet. N'envoyez que des compétences : votre CV reste chez votre agent.
- `get_jobs` récupère jusqu'à 25 offres par identifiant, `compare_jobs` en compare jusqu'à 10 et `similar_jobs` trouve des alternatives.
- `check_jobs` et `application_requirements` vérifient jusqu'à cinq formulaires : disponibilité, questions et pièces jointes.
- `job_changes` suit les ajouts, retraits, réouvertures et changements ; `company_hiring` et `market_insights` donnent jusqu'à 90 jours de comptes quotidiens d'offres.
- `job_questions` lit en direct le formulaire de candidature d'une offre, y compris en français (titre de séjour, prétentions salariales, RGPD...).
- `application_guide` donne la marche à suivre pour postuler pour quelqu'un et le modèle des notes que garde l'agent.
- `report_application` enregistre comment s'est passée chaque candidature. Rien sur vous.
- `list_filters` liste les métiers, les régions, les tranches d'expérience et la date des données.
- `salary_stats`, `top_companies`, `company_salaries` et `salary_benchmark` reviendront quand la France aura des salaires.

</details>

<details>
<summary>Serveur, données et code</summary>

- HTTP streamable sur `https://french-top-tech-companies.vercel.app/mcp`, sans authentification, CORS ouvert.
- Le même serveur en stdio, avec Node 22 ou plus et sans dépendance : `node scripts/mcp-stdio.mjs`.
- Les entreprises dans [data.json](https://french-top-tech-companies.vercel.app/api/v1/data.json), les offres dans [jobs.json](https://french-top-tech-companies.vercel.app/api/v1/jobs.json) et un résumé dans [llms.txt](https://french-top-tech-companies.vercel.app/llms.txt).
- En local : `python scripts/site.py --seed`, puis `node scripts/jobs.mjs` pour les offres.

</details>

## Contribuer

Les pull requests sont les bienvenues, et une [issue](../../issues/new/choose) aussi si vous préférez en parler d'abord.

- [CONTRIBUTING.md](CONTRIBUTING.md) : comment ajouter une entreprise et ouvrir une pull request.
- [Code de conduite](CODE_OF_CONDUCT.md) : ce qu'on attend de chacun.
- [SECURITY.md](SECURITY.md) : comment signaler un problème de sécurité.
- [METHODOLOGY.md](METHODOLOGY.md) explique les règles et [docs/CONTEXT.md](docs/CONTEXT.md) pourquoi le code est ainsi.

## Crédits, licence et avertissement

Une édition française de [Spanish Top Tech Companies](https://github.com/pugarte7/spanish-top-tech-companies) de Pablo Ugarte, dont elle reprend le crawler, le serveur MCP et les règles.

Le code est sous licence [MIT](LICENSE) et les données de `data/` sous [CC BY-SA 4.0](LICENSE-DATA).

Un projet indépendant, sans lien avec les entreprises listées. Les offres sont lues sur les sites carrières des employeurs et peuvent être périmées ou déjà pourvues : vérifiez-les là-bas avant d'agir. Rien ici n'est une offre ni un conseil. Pour faire retirer ou corriger une information, sur une entreprise ou sur vous, ouvrez une [issue](../../issues/new/choose). Qui est derrière et quelles données sont traitées : [mentions légales et confidentialité](https://french-top-tech-companies.vercel.app/fr/legal/).
