#!/usr/bin/env python3
"""
🎯 MVP Niche Agent
Propose un MVP niche avec positionnement spécifique pour étudiants
"""

import os
import json
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

class MVPNicheAgent:
    def __init__(self):
        self.client = OpenAI(api_key=os.getenv('OPENAI_API_KEY'))

    def generate_business_ideas(self, original_idea):
        """
        Prend une idée de base et génère des idées business claires
        """

        prompt = f"""
        Analyse cette opportunité SaaS puis propose UNE IDÉE BUSINESS SIMPLE qui clone une fonctionnalité d'un concurrent pour une niche spécifique.

        MARCHÉ ANALYSÉ:
        {original_idea}

        MISSION: Cloner UNE fonctionnalité d'un concurrent et l'adapter à un secteur niche précis

        RECHERCHE OBLIGATOIRE:
        1. ANALYSE MARCHÉ (taille, croissance en €)
        2. TOP 5 CONCURRENTS avec leurs fonctionnalités principales
        3. CHOISIR 1 fonctionnalité à cloner
        4. IDENTIFIER 1 secteur niche qui a besoin de cette fonctionnalité
        5. CRÉER l'idée business adaptée à cette niche

        IMPORTANT: Répondre UNIQUEMENT en JSON valide, mais avec du contenu narratif dans les champs

        FORMAT JSON (sans texte avant/après):
        {{
            "enriched_saas": {{
                "original_idea": "{original_idea}",
                "market_research": {{
                    "market_size": {{
                        "current_value": "€X.X Md en 2024",
                        "projected_value": "€X.X Md en 2030",
                        "cagr": "XX.X%",
                        "source_url": "URL analyste"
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
                    "positionnement_recommande": "Comment se différencier"
                }},
                "business_idea": {{
                    "title": "Service X qui fait Y (€Z ARR)",
                    "context": "Contexte du marché et opportunité en 2-3 phrases (style narratif)",
                    "value_proposition": "Explication précise de ce que fait le business, quelle fonctionnalité on clone de quel concurrent, et pour quel secteur niche spécifique",
                    "revenue_model": "Comment on génère les revenus avec 3 canaux principaux",
                    "competitive_clone": "Quelle fonctionnalité exacte on clone de quel concurrent",
                    "niche_adaptation": "Comment on adapte cette fonctionnalité pour le secteur niche choisi",
                    "arr_estimate": "€XXk ARR"
                }},
                "sources": [
                    "URL source 1",
                    "URL source 2"
                ]
            }}
        }}

        CRITÈRES QUALITÉ:
        ✅ ANALYSE MARCHÉ simple (taille en €, croissance)
        ✅ TOP 5 concurrents avec leurs fonctionnalités principales
        ✅ CLONE d'UNE fonctionnalité précise d'un concurrent
        ✅ ADAPTATION à UN secteur niche spécifique
        ✅ FORMAT NARRATIF comme dans l'exemple fourni
        ✅ Pas d'acronymes techniques (TTS → conversion texte-voix)
        ✅ 3 canaux de revenus détaillés

        EXEMPLE CONTENU JSON:
        "context": "La conversion texte-voix est devenue stratégique dans de nombreux domaines. ElevenLabs domine avec sa fonctionnalité de clonage vocal, mais les restaurants ont un besoin spécifique non couvert.",
        "value_proposition": "Clone la fonctionnalité de clonage vocal d'ElevenLabs mais adapté spécifiquement aux restaurants. L'outil permet aux restaurateurs de créer en 2 minutes des annonces audio dans leur propre voix pour leurs réseaux sociaux, systèmes téléphoniques et applications de livraison.",
        "revenue_model": "Abonnements mensuels (€49/mois), formations personnalisées (€200/session), et partenariats avec plateformes de livraison (€5 par restaurant intégré)."

        ATTENTION: Répondre SEULEMENT avec le JSON valide, rien d'autre avant ou après.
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
            return {"error": f"Erreur génération MVP: {e}"}

def test_mvp_niche():
    """Test avec une idée de base"""

    # Idée de base - peut être changée facilement
    original_idea = "Application de Text to Speech (clone minimaliste d'Eleven Labs)"

    print("🎯 Business Ideas Generator - Test\n")
    print(f"💡 Idée de base: {original_idea}\n")
    print("🔍 Recherche en cours...\n")

    agent = MVPNicheAgent()
    business_data = agent.generate_business_ideas(original_idea)

    # Sauvegarder dans un fichier JSON
    output_file = "business_ideas_result.json"
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(business_data, f, indent=2, ensure_ascii=False)

    print(f"✅ Idées business sauvegardées dans {output_file}")

    # Afficher l'idée générée
    if 'enriched_saas' in business_data and 'business_idea' in business_data['enriched_saas']:
        idea = business_data['enriched_saas']['business_idea']
        print("\n🚀 IDÉE BUSINESS GÉNÉRÉE:")
        print("=" * 60)
        print(f"\n💡 {idea['title']}")
        print(f"\n📖 CONTEXTE:")
        print(f"{idea['context']}")
        print(f"\n🎯 PROPOSITION DE VALEUR:")
        print(f"{idea['value_proposition']}")
        print(f"\n💰 MODÈLE DE REVENUS:")
        print(f"{idea['revenue_model']}")
        print(f"\n🔄 CLONE: {idea['competitive_clone']}")
        print(f"\n🎯 NICHE: {idea['niche_adaptation']}")
        print(f"\n📊 POTENTIEL: {idea['arr_estimate']}")
    else:
        print(json.dumps(business_data, indent=2, ensure_ascii=False))

if __name__ == "__main__":
    test_mvp_niche()