# 🔍 Configuration Google Keyword Planner API

Guide étape par étape pour intégrer l'API Google Ads Keyword Planner dans le projet.

## 📋 Prérequis

- Compte Google
- Carte de crédit (pour activer Google Ads, même gratuit)
- Python avec `google-ads` library

## 🚀 Étapes de configuration

### 1. Créer un compte Google Ads

```bash
# 1. Aller sur https://ads.google.com
# 2. Créer un compte publicitaire
# 3. Configurer campagne (peut être mise en pause immédiatement)
# 4. Noter votre CUSTOMER_ID (format: 123-456-7890)
```

### 2. Activer l'API Google Ads

```bash
# 1. Google Cloud Console: https://console.cloud.google.com
# 2. Créer nouveau projet ou sélectionner existant
# 3. Activer "Google Ads API"
# 4. Credentials > Create Credentials > OAuth 2.0 Client ID
# 5. Type: Desktop Application
# 6. Télécharger le JSON des credentials
```

### 3. Installation des dépendances

```bash
pip install google-ads==24.1.0
```

### 4. Configuration des credentials

Créer `google-ads.yaml` :

```yaml
# Google Ads API Configuration
developer_token: "YOUR_DEVELOPER_TOKEN"
client_id: "YOUR_CLIENT_ID"
client_secret: "YOUR_CLIENT_SECRET"
refresh_token: "YOUR_REFRESH_TOKEN"
login_customer_id: "YOUR_CUSTOMER_ID"

# Optional
use_proto_plus: False
```

### 5. Obtenir le Developer Token

```bash
# 1. Google Ads > Tools & Settings > API Center
# 2. Demander Developer Token (peut prendre 24-48h)
# 3. Statut "Under review" puis "Approved"
```

### 6. Générer Refresh Token

```python
# generate_refresh_token.py
from google_auth_oauthlib.flow import InstalledAppFlow

SCOPES = ['https://www.googleapis.com/auth/adwords']

def main():
    flow = InstalledAppFlow.from_client_secrets_file(
        'client_secrets.json', SCOPES)

    credentials = flow.run_local_server(port=0)

    print(f'Refresh token: {credentials.refresh_token}')
    print(f'Access token: {credentials.token}')

if __name__ == '__main__':
    main()
```

## 🔧 Intégration dans le projet

### 1. Ajouter à requirements.txt

```txt
google-ads==24.1.0
google-auth-oauthlib==1.0.0
```

### 2. Créer module keyword_planner.py

```python
#!/usr/bin/env python3
"""
📊 Google Keyword Planner Integration
"""

import os
from google.ads.googleads.client import GoogleAdsClient
from google.ads.googleads.errors import GoogleAdsException

def get_keyword_volume(keyword, customer_id):
    """Récupère le volume de recherche mensuel"""

    try:
        client = GoogleAdsClient.load_from_storage("google-ads.yaml")

        keyword_plan_idea_service = client.get_service("KeywordPlanIdeaService")

        request = client.get_type("GenerateKeywordIdeasRequest")
        request.customer_id = customer_id
        request.language = "languageConstants/1000"  # Français
        request.geo_target_constants.append("geoTargetConstants/2250")  # France

        # Keyword seed
        request.keyword_seed.keywords.append(keyword)

        response = keyword_plan_idea_service.generate_keyword_ideas(request)

        for idea in response:
            if idea.text.lower() == keyword.lower():
                volume = idea.keyword_idea_metrics.avg_monthly_searches
                competition = idea.keyword_idea_metrics.competition.name

                return {
                    "keyword": keyword,
                    "volume": volume,
                    "competition": competition,
                    "cpc_low": idea.keyword_idea_metrics.low_top_of_page_bid_micros / 1_000_000,
                    "cpc_high": idea.keyword_idea_metrics.high_top_of_page_bid_micros / 1_000_000
                }

        return {"keyword": keyword, "volume": 0, "competition": "UNKNOWN"}

    except GoogleAdsException as ex:
        print(f"❌ Erreur Google Ads: {ex}")
        return None
    except Exception as e:
        print(f"❌ Erreur générale: {e}")
        return None

def get_related_keywords(seed_keyword, customer_id, max_results=10):
    """Récupère des mots-clés associés"""

    client = GoogleAdsClient.load_from_storage("google-ads.yaml")
    keyword_plan_idea_service = client.get_service("KeywordPlanIdeaService")

    request = client.get_type("GenerateKeywordIdeasRequest")
    request.customer_id = customer_id
    request.language = "languageConstants/1000"
    request.geo_target_constants.append("geoTargetConstants/2250")

    request.keyword_seed.keywords.append(seed_keyword)

    response = keyword_plan_idea_service.generate_keyword_ideas(request)

    keywords = []
    for i, idea in enumerate(response):
        if i >= max_results:
            break

        keywords.append({
            "keyword": idea.text,
            "volume": idea.keyword_idea_metrics.avg_monthly_searches,
            "competition": idea.keyword_idea_metrics.competition.name
        })

    return keywords

# Test function
def test_api():
    """Test de l'API"""
    CUSTOMER_ID = "YOUR_CUSTOMER_ID"  # Remplacer

    result = get_keyword_volume("project management tool", CUSTOMER_ID)
    print(f"Test result: {result}")

if __name__ == "__main__":
    test_api()
```

### 3. Intégrer dans main.py

```python
# Dans main.py, ajouter :
from keyword_planner import get_keyword_volume

def enrich_with_google_data(ideas, customer_id):
    """Enrichit les idées avec données Google"""

    for idea in ideas:
        keyword = idea['main_keyword']
        print(f"📊 Recherche volume pour: {keyword}")

        data = get_keyword_volume(keyword, customer_id)
        if data:
            idea['search_volume'] = data['volume']
            idea['competition'] = data['competition']
            idea['cpc_range'] = f"{data['cpc_low']:.2f}-{data['cpc_high']:.2f}€"
        else:
            idea['search_volume'] = 0
            idea['competition'] = 'UNKNOWN'

    return ideas
```

## ⚠️ Points d'attention

### Limitations
- **Test Account** : Volume limité à 1000 requêtes/mois
- **Production** : Nécessite dépenser €1+ en ads pour accès complet
- **Rate Limits** : Max 1000 requêts/jour pour comptes test

### Alternatives moins chères
- **pytrends** (Google Trends) : Gratuit mais données relatives
- **DataForSEO** : API payante mais plus accessible
- **Ahrefs/SEMrush APIs** : Payant mais plus complet

### Configuration .env

```bash
# Ajouter dans .env
GOOGLE_ADS_CUSTOMER_ID=123-456-7890
GOOGLE_ADS_DEVELOPER_TOKEN=your_dev_token
```

## 🧪 Test rapide

```python
# test_google_ads.py
from keyword_planner import test_api

if __name__ == "__main__":
    test_api()
```

## 📝 Checklist

- [ ] Compte Google Ads créé
- [ ] API activée dans Google Cloud Console
- [ ] Developer Token approuvé
- [ ] Credentials OAuth configurés
- [ ] Refresh token généré
- [ ] google-ads.yaml configuré
- [ ] Test API réussi

## 🆘 Troubleshooting

**Erreur "CUSTOMER_NOT_WHITELISTED"**
→ Developer token pas encore approuvé

**Erreur "AUTHENTICATION_ERROR"**
→ Vérifier refresh_token et client credentials

**Volume = 0 pour tous les keywords**
→ Compte test, besoin de dépenser €1+ pour données réelles

## 📚 Ressources

- [Google Ads API Documentation](https://developers.google.com/google-ads/api)
- [Python Client Library](https://github.com/googleads/google-ads-python)
- [Keyword Planner Guide](https://support.google.com/google-ads/answer/7337243)