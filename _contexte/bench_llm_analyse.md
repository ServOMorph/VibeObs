# Banc d'essai Codex : analyse (2026-12-06, 16 résultats, 4 modèles x 4 tâches)
Résultat : les quatre modèles (gpt-6-luna, 6.1-terra, 6.2-sol, 6.2-astra) obtiennent exactement les mêmes scores : t1 5/5, t2 4/4, t4 7/7, t3 4/5.
1. Aucune différence de qualité mesurée : le banc ne permet pas de classer les modèles.
2. t3 (refactorisation) : CAUSE TROUVÉE ET CORRIGÉE (10:40). Le test test_cumul attendait 908.55 ; le code d'origine donne 863.55 (1010 -10 % = 909, puis -5 % = 863.55, calcul exécuté). Le test était faux : les quatre modèles étaient en réalité corrects. Valeur corrigée dans tests/bench_llm/taches.json ; le banc n'a pas été rejoué. Les résultats t3 (4/5) sont donc à lire comme 5/5 probable, à confirmer par un nouveau passage.
3. Tokens manquants pour 6 résultats sur 16 : le coût ne se compare pas encore. Là où il est mesuré : terra 7635 (t1), 7778 (t3), 9303 (t4) ; astra 6879 (t1), 7536 (t4) ; sol 14950 (t1), 28536 (t4) ; luna 30983 (t1), 13050 (t2), 11643 (t4).
4. Durée : 27 à 55 s, sans écart net.
Conclusion provisoire (hypothèse, non vérifiée plus loin) : choisir le moins coûteux = terra ou astra (tokens les plus bas quand mesurés), à confirmer après correction de t3 et mesure complète des tokens. Pas de table de choix définitive à écrire avant.
Suite proposée : compléter la mesure des tokens (6 résultats sur 16 manquants) ; repasser le banc avec t3 corrigé.

## Second passage (10:55, t3 corrigé, 16 appels, resultats_2.jsonl)
Qualité : les 4 modèles réussissent 21 tests sur 21 (t3 passe à 5/5 : le test était bien la cause).
Tokens totaux (4 tâches) : terra 30 892 (le plus bas, mesure complète) ; luna 65 921 (une mesure manquante, donc minimum) ; astra 67 595 (une valeur isolée à 44 473 sur t3 contre 6 640 à 9 755 ailleurs) ; sol 95 982.
Durée : terra la plus courte sur 3 tâches sur 4 (33 à 54 s).
Conclusion (limites : 4 tâches, un seul passage, forte variance des tokens) : à qualité égale, terra est le moins coûteux ; astra est comparable hors valeur isolée ; sol est le plus cher. Choix proposé pour la délégation de code court : gpt-6.1-terra par défaut. À confirmer par un second passage avant de l'inscrire dans la politique de délégation.
