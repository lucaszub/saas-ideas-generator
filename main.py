#!/usr/bin/env python3
"""
🚀 SaaS Opportunity Generator
Génère et analyse des opportunités SaaS par industrie
"""

import os
import json
import pandas as pd
from dotenv import load_dotenv


# Configuration
load_dotenv()

def get_openai_client():
    """Initialise client OpenAI avec gestion de versions"""
    try:
        from openai import OpenAI
        return OpenAI(api_key=os.getenv('OPENAI_API_KEY'))
    except Exception:
        # Fallback pour anciennes versions
        import openai
        openai.api_key = os.getenv('OPENAI_API_KEY')
        return openai

INDUSTRIES = ["FinTech", "HealthTech", "EdTech", "E-commerce", "Marketing"]

def generate_saas_ideas(industry, num_ideas=3):
    """Génère des idées SaaS optimisées pour recherche"""

    prompt = f"""
    Tu es un expert en création de SaaS. Génère {num_ideas} idées innovantes pour {industry}.

    Critères OBLIGATOIRES:
    - Problèmes concrets avec marché payant
    - Faisable pour 1-2 développeurs en 3-6 mois
    - Mots-clés recherchables (anglais de préférence)
    - Éviter "IA" générique, être spécifique

    Format JSON EXACT (sans texte avant/après):
    [
        {{
            "name": "Nom court et mémorable",
            "description": "Problème résolu en 1 phrase claire",
            "main_keyword": "keyword en anglais recherchable",
            "target_audience": "Qui paie (PME, freelances, etc.)",
            "difficulty": 7,
            "revenue_estimate": "1-3K€/mois",
            "hook": "Angle unique vs concurrence"
        }}
    ]
    """

    try:
        client = get_openai_client()

        if hasattr(client, 'chat'):
            # Nouvelle version OpenAI
            response = client.chat.completions.create(
                model="gpt-4.1",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.8
            )
            result = response.choices[0].message.content
        else:
            # Ancienne version
            response = client.ChatCompletion.create(
                model="gpt-4",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.8
            )
            result = response.choices[0].message.content

        # Parse JSON proprement
        if "```json" in result:
            result = result.split("```json")[1].split("```")[0]
        elif "```" in result:
            result = result.split("```")[1]

        ideas = json.loads(result.strip())

        # Ajoute métadonnées
        for idea in ideas:
            idea['industry'] = industry
            idea['generated_at'] = pd.Timestamp.now().isoformat()

        return ideas

    except Exception as e:
        print(f"❌ Erreur {industry}: {e}")
        return []


def analyze_ideas(df):
    """Analyse rapide des idées générées"""
    print("\n📊 ANALYSE RAPIDE:")
    print(f"• Total idées: {len(df)}")
    print(f"• Difficulté moyenne: {df['difficulty'].mean():.1f}/10")
    print(f"• Industries: {', '.join(df['industry'].unique())}")


    print("\n🎯 TOP 5 PLUS PROMETTEUSES:")
    # Score simple basé sur la difficulté
    df['score'] = 10 - df['difficulty']

    top5 = df.nlargest(5, 'score')

    for i, (_, idea) in enumerate(top5.iterrows(), 1):
        print(f"{i}. {idea['name']} ({idea['main_keyword']})")
        print(f"   {idea['hook']} | Difficulté: {idea['difficulty']}/10")

def main():
    """Pipeline principal amélioré"""
    print("🚀 Génération d'opportunités SaaS...\n")

    # Vérification API
    if not os.getenv('OPENAI_API_KEY'):
        print("❌ OPENAI_API_KEY manquante dans .env")
        return

    all_ideas = []

    # Test initial
    print("🧪 Test FinTech...")
    ideas = generate_saas_ideas("FinTech", 2)

    if not ideas:
        print("❌ Test échoué - vérifiez votre clé API")
        return

    print("✅ Test réussi!")
    all_ideas.extend(ideas)

    # Continue avec toutes les industries
    for industry in INDUSTRIES:
        print(f"\n📊 {industry}...")
        ideas = generate_saas_ideas(industry, 3)
        if ideas:
            print(f"✅ {len(ideas)} idées")
            all_ideas.extend(ideas)
        else:
            print(f"❌ Échec {industry}")

    # Sauvegarde et analyse
    if all_ideas:
        df = pd.DataFrame(all_ideas)

        df.to_csv('saas_ideas.csv', index=False)
        print(f"\n💾 {len(all_ideas)} idées sauvées dans saas_ideas.csv")

        analyze_ideas(df)
    else:
        print("❌ Aucune idée générée")

if __name__ == "__main__":
    main()