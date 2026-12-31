# Labre pour Python

**Bêta 0.1.0b2**. 81 opérations REST et 15 itérateurs paginés. Cette préversion cible le contrat OpenAPI joint à la publication GitHub. Les nouvelles routes nécessitent une API compatible. Le paquet se construit depuis les sources.

Python 3.10+ sans dépendance d’exécution. Depuis le dépôt, installez avec `uv pip install .` ou `python -m pip install .`.

Définissez `LABRE_BASE_URL` avec l’origine HTTPS de confiance du connecteur, sans chemin ni `/v1`. En local, vous pouvez utiliser `http://127.0.0.1:5176`. Les clients refusent les redirections. Gardez `LABRE_TOKEN` côté serveur et fournissez le jeton personnel ou le jeton d’accès OAuth sans le préfixe `Bearer`.

```python
import os
from labre_client import LabreClient

client = LabreClient(
    base_url=os.environ["LABRE_BASE_URL"],
    token=os.environ["LABRE_TOKEN"],
    timeout=30,
)
client.list_workspaces()
for batch in client.iter_list_pages({"limit": 25}):
    print("Suite disponible" if batch.get("nextCursor") else "Fin")
```

[Référence des méthodes](ROUTES.md). Exemple de lecture avec identifiant et filtre : `client.query_base("id", {"limit": 10})`. Le délai réseau `timeout` est en secondes par opération de socket.

Les méthodes renvoient le JSON du serveur. L’itérateur conserve les filtres et suit `nextCursor` jusqu’à la dernière réponse. Pour les routes avec un identifiant, passez-le en premier, puis les paramètres GET ou le corps JSON du POST. Utilisez les noms exacts du contrat REST. La recherche attend `q` et `workspace_id`, la bibliothèque accepte `workspaceId` et une liste `tag`.

Pour OAuth, fournissez éventuellement une fonction `refresh` sans argument, asynchrone en JavaScript et synchrone en Python. Après un premier 401, elle doit renvoyer un nouveau jeton d’accès. Le client rejoue alors la requête une seule fois. L’application gère le consentement et conserve le jeton de renouvellement.

Interceptez `LabreError` et consultez `status`, `code`, `reason` et `row`. Un délai dépassé donne `status` égal à 0 et le code `timeout`. Après un 429, attendez le délai indiqué par `Retry-After` (`retryAfter` en JavaScript, `retry_after` en Python) avant de réessayer. Les clients ne relancent automatiquement aucune requête sur un 429 ou une erreur réseau. Vérifiez le résultat d’une écriture interrompue avant de la répéter.

Le dernier quota reçu est accessible via `client.rateLimit` ou `client.rate_limit`. Les champs `limit`, `remaining` et `reset` reprennent les en-têtes bruts, lorsqu’ils sont présents.

## Développement

```sh
uv run --locked python -m unittest discover -s tests
uv build
```

Les tests utilisent un transport simulé. Avec les deux variables définies, `uv run smoke.py` vérifie uniquement la lecture de `GET /v1/workspaces` sans afficher les données.
