---
type: spec
description: Étude des IA à quota gratuit pour déléguer depuis un agent de code local ; rien testé
tags: spec, délégation, quotas, gratuit
maj: 2026-11-29
---

# Délégation à des IA gratuites depuis un agent de code local (état au 2026-11-29)

Budget consommé : 20/20 recherches et pages. Aucun compte créé, aucune API appelée : rien n'est testé.
[O] = page officielle lue ; [Or] = officiel vu via résumé de recherche seulement ; [T] = tiers ; * = connaissance antérieure, non revérifiée.

## Tableau comparatif

| Service | Appel | Quota gratuit | Quota lisible par programme | CB / téléphone | Usage automatisé (conditions) | Données / hébergement | Tâches (opinion) | Source |
|---|---|---|---|---|---|---|---|---|
| OpenRouter modèles `:free` | API, compatible OpenAI* | 20 req/min ; 50 req/jour (<10 crédits achetés), 1000/jour (>=10) [O] | Oui : `GET /api/v1/key`, champ `free_model_daily_requests` (used, limit, remaining) [O] | Non trouvé ; achat requis pour 1000/jour | API ; clause sur l'automatisation non trouvée | Réglage pour exclure les fournisseurs qui entraînent (gratuit et payant séparés) ; pays selon fournisseur, non trouvé [O] | Résumés, génération templée, seconde relecture | S1, S2 |
| Gemini API (clé AI Studio) | API, compatible OpenAI* | Existe ("unpaid quota") ; chiffres non trouvés | Non trouvé | Non trouvé | Google recommande cette clé pour les agents tiers [O] | Gratuit : contenu utilisé pour améliorer les services, relecture humaine possible. EEE/CH/UK : clause spécifique étendant un régime au quota gratuit (extrait tronqué, probablement celui des données du payant : à relire). Pays non trouvé | Gros contextes*, analyse, tests | S3, S4 |
| Groq | API, compatible OpenAI* | Plan Free existant ; chiffres Free non trouvés. Référence Developer : gpt-oss-120b 30 req/min, 1000/jour, 8K tokens/min, 200K/jour [O] | Oui : en-têtes `x-ratelimit-remaining-requests` (jour) et `-tokens` (minute) [O] | Non trouvé | Non trouvé | Non trouvé | Tâches courtes et rapides ; contexte large exclu si 8K/min | S5 |
| Z.ai GLM-4.7-Flash, 4.5-Flash, 4.6V-Flash | API, compatible OpenAI* | Prix 0 [O] ; limites non publiées sur la page. [T] contradictoires : ~1000 req/jour, 1 requête simultanée | Non trouvé (console, selon [T]) | Non trouvé ; téléphone ou e-mail à l'inscription évoqué | Clause III.4(b) interdit les "automated means to access this service" à des fins non autorisées : portée sur l'API ambiguë [O] | API : pas d'usage pour développer sans accord (IV.7) ; mais IV.3(a) autorise l'usage de contenu non personnel des particuliers. Droit de Singapour ; stockage hors juridiction permis, lieu non précisé [O, 2026-04-14] | Tâches non sensibles, templées | S6, S7 |
| Mistral (Vibe CLI / API / Codestral) | CLI Vibe ; API | Free : budget mensuel Vibe non chiffré, "It doesn't include API access" [O]. La doc CLI dit qu'une clé fonctionne en Free [Or] : contradiction | Tableau de bord console [O] ; programmatique non trouvé | Facturation obligatoire pour une clé API [O] ; téléphone : [T] non confirmé | Non trouvé | [T] : entraînement possible sur le plan gratuit. Pays non trouvé | Code (si budget Vibe suffisant) | S8, S9 |
| Antigravity CLI `agy` | CLI `agy -p` | Non chiffré ; renouvellement hebdomadaire [T] | Non trouvé | Compte Google ; reste non trouvé | Interdit en pratique, voir ci-dessous [O] | Opt-out de collecte dans les réglages [O] ; pays non trouvé | Aucune pour ce besoin | S10, S11 |
| Cerebras | API | Pas de gratuit permanent : 5 $ pendant 30 jours après moyen de paiement [O] | En-têtes non documentés | CB exigée | Non trouvé | Non trouvé | Écarté | S12 |
| DeepSeek | API | [T] contradictoires : 5 M tokens à l'inscription (30 j) ou aucun | Non trouvé | Non trouvé | Non trouvé | Non trouvé | Non retenu | S13 |
| Moonshot Kimi | API | Aucun palier gratuit permanent confirmé [T] | Non trouvé | Non trouvé | Non trouvé | Non trouvé | Non retenu | S13 |
| MiniMax | API | [T] contradictoires : crédit ¥15 à l'inscription ou payant seul | Non trouvé | Non trouvé | Non trouvé | Non trouvé | Non retenu | S13 |

## Google `agy` : le pilotage par un autre agent est-il autorisé ? Non sur les offres grand public
- FAQ officielle : "Antigravity CLI headless mode (`agy -p`) is intended for direct scripting and CI workflows." puis "Wrapping `agy` inside third-party coding agents or applications, or automating account rotation, is not supported under consumer plans."
- Même FAQ : "Using third-party software, tools, or services to access Antigravity is a violation of our Terms of Service" ; "Such actions can result in suspension or termination of your account."
- Alternative citée : "To use a third-party coding agent with Gemini, we recommend using a Gemini Enterprise or Google AI Studio API key."
- Une réponse du forum Google (2026-09-30, statut d'employé non indiqué) juge le lancement local permis ; relance du 2026-10-01 sans réponse officielle visible. Elle ne prévaut pas sur la FAQ.

## Écartés (disparus)
- Qwen Code gratuit : OAuth arrêté le 2026-04-15 (1000 puis 100 req/jour avant) ; l'outil reste open source mais sans inférence offerte [T, S14].
- GitHub Models : retiré le 2026-07-30, API comprise [Or, S15].
- Gemini CLI pour comptes individuels gratuits : arrêté le 2026-06-18 au profit d'`agy` [T, S10].

## Classement
**À essayer d'abord**
1. OpenRouter `:free` : seul quota gratuit à la fois chiffré (officiel) et lisible par programme. 50 req/jour est étroit.
2. Gemini API avec clé AI Studio : voie que Google désigne pour les agents tiers. Relever le quota dans la console avant tout.
3. Groq : quota restant lisible dans les en-têtes ; chiffres Free à relever dans le compte.
4. En réserve : Z.ai Flash, après lecture de la clause d'automatisation, sans code confidentiel.

**À éviter, et pourquoi**
- `agy` piloté par Claude Code : non pris en charge, risque de suspension du compte Google.
- Cerebras : CB et crédit expirant en 30 jours.
- Mistral comme API gratuite : la doc d'usage l'exclut. Vibe CLI à vérifier dans la console (budget non chiffré, mode headless non vérifié ici).
- DeepSeek, Kimi, MiniMax : aucun gratuit durable confirmé. Tencent TokenHub annonce jusqu'à 1 M tokens par modèle aux nouveaux comptes jusqu'au 2026-12-31 (S16, non lu) : ponctuel.

## Surveillance des quotas
- OpenRouter : interroger `/api/v1/key` avant chaque lot ; limiter à 20 req/min (non rapporté par ce point d'accès).
- Groq : journaliser les en-têtes `x-ratelimit-*` de chaque réponse ; sur 429, respecter `retry-after`.
- Gemini, Z.ai, Mistral : aucune lecture programmatique trouvée ; compteur local (requêtes, tokens, date) et arrêt sur 429.

## Réserves
- Orchestrer et vérifier la sortie coûte aussi des tokens Claude : déléguer seulement les tâches dont le volume dépasse nettement ce coût (opinion).
- Avec un palier gratuit, considérer le contenu envoyé comme potentiellement conservé ou réutilisé : ni secret ni donnée client.

## Sources (consultées le 2026-11-29 ; sans date = page non datée)
- S1 https://openrouter.ai/docs/api/reference/limits ; S2 https://openrouter.ai/docs/guides/privacy/provider-logging
- S3 https://aistudio.google.com/docs/terms (en vigueur 2026-03-23) ; S4 https://antigravity.google/docs/faq
- S5 https://console.groq.com/docs/rate-limits
- S6 https://docs.z.ai/guides/overview/pricing ; S7 https://docs.z.ai/legal-agreement/terms-of-use (2026-04-14)
- S8 https://docs.mistral.ai/admin/user-management-finops/tier ; S9 [T] https://www.aifreeapi.com/en/posts/mistral-api-free-tier ; doc CLI : https://docs.mistral.ai/vibe/code/cli/api-keys-profiles
- S10 [T/forum] https://discuss.ai.google.dev/t/is-invoking-the-official-agy-cli-from-a-local-ai-coding-assistant-allowed-on-an-individual-google-ai-account/185992 ; [T] https://sharkly.ai/blog/is-antigravity-free/ ; S11 = S4
- S12 https://inference-docs.cerebras.ai/support/rate-limits
- S13 [T] https://pricepertoken.com/endpoints/deepseek/free ; https://china-llm.com/blog/chinese-llm-api-free-tiers ; https://yangmao.ai/en/providers/minimax/api-pricing/
- S14 [T] https://decrypt.co/364501/alibaba-shuts-down-free-tier-qwen-code
- S15 https://github.blog/changelog/2026-07-30-github-models-is-now-retired/ ; S16 https://www.tencentcloud.com/act/pro/tokenhub
