#!/usr/bin/env python3
"""
🤖 Générateur d'idées SaaS AI/ML
Pour développeur solo
"""

import os
import json
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

def generate_ai_saas_ideas():
    """Génère des idées SaaS AI/ML faisables par 1 personne"""

    prompt = """
    Génère 5 idées de SaaS AI/ML faisables par 1 développeur solo. Style: clones minimalistes d'outils existants.

    EXEMPLES DU STYLE VOULU:
    - "Application de Text to Speech (clone minimaliste d'Eleven Labs)"
    - "Application pour retirer le fond d'une image (clone minimaliste de Remove.bg)"
    - "Générateur de voix IA (version simplifiée de Murf)"

    OBLIGATOIRE POUR CHAQUE IDÉE:
    - Recherche 2 INDICATEURS MARCHÉ PRÉCIS avec sources d'analystes
    - Utilise des sources comme: futuremarketinsights.com, marketsandmarkets.com, grandviewresearch.com
    - Trouve des concurrents RÉELS avec URLs

    JSON FORMAT (sans texte avant/après):
    {
        "ai_saas_ideas": [
            {
                "name": "Application de [fonction] (clone minimaliste de [concurrent])",
                "themes": ["Theme 1", "Theme 2", "Theme 3", "Theme 4"],
                "description": "Problème résolu, qui paie, pourquoi c'est rentable. 3-4 phrases minimum.",
                "target_market": "Qui exactement paie pour ça",
                "inspired_by": {
                    "competitor_name": "Nom concurrent exact",
                    "competitor_url": "URL réelle du concurrent",
                    "simplified_approach": "Comment tu simplifies leur approche"
                },
                "market_indicators": {
                    "indicator_1": {
                        "metric": "Taille du marché / Croissance / Volume",
                        "value": "Chiffre précis avec unité",
                        "source_url": "URL d'analyste (futuremarketinsights, etc.)"
                    },
                    "indicator_2": {
                        "metric": "Croissance annuelle / Adoption / Demande",
                        "value": "Chiffre précis avec unité",
                        "source_url": "URL d'analyste différente"
                    }
                },
                "difficulty_technical": "X/10",
                "difficulty_theoretical": "X/10",
                "pricing": "€X/mois",
                "development_time": "X mois"
            }
        ]
    }

    TYPES DE SAAS À GÉNÉRER:
    - Outils de voix/audio IA (TTS, clonage vocal, transcription)
    - Outils d'image/vidéo IA (background removal, upscaling, generation)
    - Outils de texte IA (résumé, traduction, copywriting)
    - Outils d'analyse IA (données, documents, insights)
    - Outils d'automatisation IA (workflows, customer support)

    EXIGENCES SOURCES:
    ✅ Market indicators avec sources d'analystes réelles
    ✅ URLs de concurrents fonctionnels
    ✅ Pas de Wikipedia ou sources génériques
    """

    try:
        client = OpenAI(api_key=os.getenv('OPENAI_API_KEY'))

        response = client.responses.create(
            model="gpt-5",
            tools=[{"type": "web_search"}],
            input=prompt
        )

        result = response.output_text

        # Parse JSON proprement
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
        return {"error": f"Erreur génération: {e}"}

if __name__ == "__main__":
    ideas = generate_ai_saas_ideas()
    print(json.dumps(ideas, indent=2, ensure_ascii=False))