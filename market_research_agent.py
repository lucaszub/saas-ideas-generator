#!/usr/bin/env python3
"""
📊 Market Research Agent
Enrichit une idée SaaS avec données marché réelles façon Ideas Browser
"""

import os
import json
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

class MarketResearchAgent:
    def __init__(self):
        self.client = OpenAI(api_key=os.getenv('OPENAI_API_KEY'))

    def research_saas_opportunity(self, saas_idea):
        """
        Prend une idée SaaS et l'enrichit avec des données marché détaillées
        Style: Ideas Browser avec métriques custom
        """

        prompt = f"""
        Analyse cette opportunité SaaS avec des données marché RÉELLES et calcule des métriques custom.

        IDÉE SAAS À ANALYSER:
        {saas_idea.get('name', 'N/A')}

        MISSION: Enrichir avec données marché façon "Ideas Browser" - trouve des chiffres PRÉCIS et calcule des métriques custom.

        RECHERCHE OBLIGATOIRE:
        1. TAILLE MARCHÉ précise (€/$ avec années)
        2. CROISSANCE HISTORIQUE (% sur 3-5 ans)
        3. TOP 5 CONCURRENTS avec URLs réelles + CA estimé
        4. POSITIONNEMENT de chaque concurrent
        5. NICHE OPPORTUNITÉ sous-exploitée
        6. SIGNAUX TRENDS (news mentions, job postings, etc.)

        FORMAT JSON (sans texte avant/après):
        {{
            "enriched_saas": {{
                "original_idea": "{saas_idea.get('name', 'N/A')}",
                "market_research": {{
                    "market_size": {{
                        "current_value": "€X.X Md$ en 2024",
                        "projected_value": "€X.X Md$ en 2030",
                        "cagr": "XX.X%",
                        "source_url": "URL analyste"
                    }},
                    "market_segments": [
                        {{
                            "segment": "PME/Enterprise/Consumer",
                            "size_percentage": "XX%",
                            "growth_rate": "XX%/an",
                            "adoption_maturity": "Early/Growth/Mature"
                        }}
                    ],
                    "geographic_data": {{
                        "top_markets": ["USA: XX%", "Europe: XX%", "Asia: XX%"],
                        "fastest_growing": "Région avec croissance max",
                        "market_penetration": "XX% marché adressable"
                    }}
                }},
                "competition_intelligence": {{
                    "top_5_competitors": [
                        {{
                            "rank": 1,
                            "name": "Nom du concurrent",
                            "url": "URL officielle vérifiée",
                            "description": "Description courte du service",
                            "positioning": "Positionnement unique sur le marché",
                            "pricing": "€XX/mois (plan principal)",
                            "ca_estime": "€XXk-XXM/an estimé",
                            "points_forts": ["Force 1", "Force 2"],
                            "points_faibles": ["Faiblesse 1", "Faiblesse 2"],
                            "funding_total": "€XX millions levés",
                            "users_estime": "XXk utilisateurs"
                        }}
                    ],
                    "niche_opportunite": "Niche sous-exploitée identifiée",
                    "positionnement_recommande": "Comment se différencier",
                    "pricing_benchmark": {{
                        "low_end": "€XX/mois",
                        "mid_market": "€XX/mois",
                        "enterprise": "€XX/mois"
                    }}
                }},
                "trend_analysis": {{
                    "growth_signals": [
                        {{
                            "signal": "Type signal (funding, job posts, news)",
                            "trend": "+XX% increase",
                            "timeframe": "last 12 months",
                            "source": "URL source"
                        }}
                    ],
                    "technology_adoption": {{
                        "current_stage": "Early/Growth/Mainstream/Mature",
                        "adoption_pace": "Fast/Medium/Slow",
                        "key_drivers": ["Driver 1", "Driver 2"]
                    }}
                }},
                "custom_metrics": {{
                    "market_opportunity_score": "X/10",
                    "competition_intensity": "Low/Medium/High",
                    "entry_barrier": "Low/Medium/High",
                    "growth_momentum": "+XXX%",
                    "revenue_potential": "€Xk-XXk/mois réaliste",
                    "market_timing": "Perfect/Good/Too Early/Too Late"
                }},
                "business_validation": {{
                    "problem_evidence": [
                        {{
                            "evidence": "Preuve problème existe",
                            "source_url": "URL forum/reddit/study"
                        }}
                    ],
                    "willingness_to_pay": {{
                        "price_sensitivity": "Low/Medium/High",
                        "budget_range": "€XX-XXX/mois",
                        "payment_model": "Best model for this market"
                    }},
                    "market_readiness": "Score 1-10 avec justification"
                }},
                "sources": [
                    "URL source 1",
                    "URL source 2",
                    "URL source 3"
                ]
            }}
        }}

        CRITÈRES QUALITÉ:
        ✅ TOP 5 concurrents avec URLs RÉELLES vérifiables
        ✅ Description + positionnement de chaque concurrent
        ✅ CA estimé pour chaque concurrent (recherche funding, users, pricing)
        ✅ Niche d'opportunité claire et actionnable
        ✅ Données récentes (2023-2024)
        ✅ Sources vérifiables pour chaque info
        """

        try:
            response = self.client.responses.create(
                model="gpt-5",
                tools=[{"type": "web_search"}],
                input=prompt
            )

            result = response.output_text

            # Parse JSON
            if "```json" in result:
                result = result.split("```json")[1].split("```")[0]
            elif "```" in result:
                result = result.split("```")[1]

            result = result.strip()

            if not result:
                return {"error": "Réponse vide du modèle"}

            data = json.loads(result)
            return data

        except json.JSONDecodeError as e:
            return {"error": f"JSON invalide: {e}", "raw_response": result[:500]}
        except Exception as e:
            return {"error": f"Erreur recherche: {e}"}

def test_market_research():
    """Test avec une idée SaaS du batch précédent"""

    # Idée test: Text to Speech SaaS
    test_saas = {
        "name": "Application de Text to Speech (clone minimaliste d'Eleven Labs)"
    }

    print("🔍 Market Research Agent - Test\n")
    print(f"📝 Analyse de: {test_saas['name']}\n")

    agent = MarketResearchAgent()
    enriched_data = agent.research_saas_opportunity(test_saas)

    # Sauvegarder dans un fichier JSON
    output_file = "market_research_result.json"
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(enriched_data, f, indent=2, ensure_ascii=False)

    print(f"✅ Résultats sauvegardés dans {output_file}")
    print(json.dumps(enriched_data, indent=2, ensure_ascii=False))

if __name__ == "__main__":
    test_market_research()