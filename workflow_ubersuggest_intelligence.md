# 🎯 Workflow UberSuggest → Business Intelligence

## Phase 1 : Collecte Data Structurée

### 1.1 Input Concurrent
```
Concurrent de référence : "elevenlabs.io"
↓
Extraction domaines connexes : "murf.ai", "play.ht", etc.
```

### 1.2 Keywords Extraction (UberSuggest)
```
Pour chaque concurrent → Top 10 keywords
Exemple ElevenLabs :
- "text to speech" (74k, CPC $0.90, Difficulty 78)
- "ai voice generator" (45k, CPC $1.20, Difficulty 82)
- "voice cloning" (18k, CPC $2.10, Difficulty 75)
```

### 1.3 Data Points à Collecter
```json
{
  "keyword": "text to speech",
  "volume_monthly": 74000,
  "cpc_usd": 0.90,
  "seo_difficulty": 78,
  "intent": "Commercial",
  "geographic_variants": [
    "text to speech hindi: 12k",
    "text to speech spanish: 8k"
  ],
  "related_keywords": ["voice generator", "tts online"]
}
```

## Phase 2 : Scoring Intelligence

### 2.1 Market Opportunity Score
```python
def calculate_market_score(keyword_data):
    volume_score = min(keyword_data["volume"] / 10000, 10)  # Max 10
    competition_score = (100 - keyword_data["seo_difficulty"]) / 10
    commercial_score = min(keyword_data["cpc"] * 5, 10)

    return (volume_score + competition_score + commercial_score) / 3
```

### 2.2 Niche Opportunity Score
```python
def find_niche_opportunities(keywords):
    niches = []
    for kw in keywords:
        if kw["volume"] > 5000 and kw["seo_difficulty"] < 60:
            niches.append({
                "keyword": kw["keyword"],
                "opportunity": "Medium competition, good volume",
                "score": calculate_niche_score(kw)
            })
    return niches
```

## Phase 3 : Business Intelligence Layer

### 3.1 Competitive Gap Analysis
```json
{
  "market_gaps": [
    {
      "keyword": "text to speech hindi",
      "volume": 12000,
      "current_players": ["limited competition"],
      "opportunity": "Geographic niche underserved",
      "estimated_revenue": "€3k-8k/mois potential"
    }
  ]
}
```

### 3.2 MVP Sizing
```python
def estimate_mvp_potential(niche_keyword):
    monthly_searches = niche_keyword["volume"]
    conversion_rate = 0.02  # 2% realistic
    avg_price = 29  # €/mois

    potential_customers = monthly_searches * conversion_rate
    monthly_revenue = potential_customers * avg_price

    return {
        "target_customers": potential_customers,
        "revenue_potential": f"€{monthly_revenue:.0f}/mois"
    }
```

## Phase 4 : Integration dans les Agents

### 4.1 Enhanced market_research_agent.py
```python
class MarketResearchAgent:
    def __init__(self):
        self.ubersuggest_data = self.load_keyword_data()

    def enrich_with_keyword_data(self, saas_idea):
        # Recherche web classique
        market_data = self.research_saas_opportunity(saas_idea)

        # Enrichissement avec UberSuggest data
        keyword_intelligence = self.analyze_keywords(saas_idea)

        # Fusion des données
        return self.merge_intelligence(market_data, keyword_intelligence)
```

### 4.2 Structure Data Enrichie
```json
{
  "enriched_saas": {
    "market_research": "... données web classiques ...",
    "keyword_intelligence": {
      "primary_keywords": [
        {
          "keyword": "text to speech",
          "volume": 74000,
          "difficulty": 78,
          "opportunity_score": "6.2/10",
          "niche_variants": [
            "text to speech hindi: 12k vol, difficulty 45"
          ]
        }
      ],
      "market_gaps": [
        "Geographic: Hindi/Bengali TTS underserved",
        "Demographic: Kids voice generation"
      ],
      "revenue_sizing": {
        "total_addressable": "€2.1M/an (based on search vol)",
        "realistic_capture": "€15k-45k/mois (0.5-1.5% market)"
      }
    }
  }
}
```

## Phase 5 : Workflow Opérationnel

### 5.1 Routine Hebdomadaire
```
Lundi : Identifier nouveau concurrent
Mardi : Extract keywords UberSuggest (10 max)
Mercredi : Analyse + scoring data
Jeudi : Update agents avec nouvelles data
Vendredi : Test MVP recommendations
```

### 5.2 Métriques de Qualité
```
Data Quality Score:
- Freshness: Data < 30 jours
- Coverage: >5 keywords par niche
- Accuracy: CPC cohérent avec Google Ads
- Depth: Geographic variants identifiés
```

## Phase 6 : ROI Tracking

### 6.1 Avant/Après UberSuggest
```
Avant: Estimations GPT vagues
Après:
- Volume exact: 74k vs "estimation élevée"
- CPC réel: $0.90 vs "moyennement commercialisable"
- Niches précises: "hindi TTS 12k" vs "marchés émergents"
```

### 6.2 Business Impact
```
Coût: $12/mois UberSuggest
Gain: Recommandations MVP 10x plus précises
ROI: Évite développement produits non-viables
```

## Indicateurs Clés à Tracker

### Volume & Competition
- **Search Volume** : >5k/mois = viable
- **SEO Difficulty** : <60 = accessible
- **CPC** : >$0.50 = commercial intent

### Geographic Opportunities
- **Hindi/Bengali/Indonesian** : Marchés sous-exploités
- **Kids/Horror/Singing** : Segments niche

### Revenue Potential
- **2% conversion rate** sur search volume
- **€29/mois** pricing moyen
- **0.5-1.5% market capture** réaliste

## Next Steps

1. **Setup routine** collecte keywords UberSuggest
2. **Intégrer scoring** dans market_research_agent.py
3. **Tester workflow** sur 3 concurrents différents
4. **Mesurer ROI** précision recommendations vs coût abonnement