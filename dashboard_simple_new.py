import streamlit as st
import json
import pandas as pd
from datetime import datetime

# Configuration de la page
st.set_page_config(
    page_title="Générateur d'Idées Business",
    page_icon="💡",
    layout="wide"
)

# Fonction pour charger les données
@st.cache_data
def load_business_data():
    try:
        with open('business_ideas_result.json', 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        return None

# Interface principale
st.title("💡 Générateur d'Idées Business SaaS")
st.markdown("*Idée business validée par analyse de marché et données concurrentielles réelles*")

# Charger les données
business_data = load_business_data()

if business_data and 'enriched_saas' in business_data:
    enriched_saas = business_data['enriched_saas']

    # Section principale - Idée business
    st.header("🚀 Idée Business Recommandée")

    if 'business_idea' in enriched_saas:
        idea = enriched_saas['business_idea']

        # Card principale avec l'idée
        st.markdown(f"""
        <div style="
            border: 3px solid #28a745;
            border-radius: 15px;
            padding: 25px;
            margin: 20px 0;
            background: linear-gradient(135deg, #f8f9fa 0%, #e9ecef 100%);
            box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
        ">
            <h2 style="color: #28a745; margin-top: 0;">
                🎯 {idea['title']}
            </h2>
        </div>
        """, unsafe_allow_html=True)

        # Contexte
        st.subheader("📖 Contexte du Marché")
        st.write(idea['context'])

        # Proposition de valeur
        st.subheader("🎯 Proposition de Valeur")
        st.write(idea['value_proposition'])

        # Colonnes pour les détails
        col1, col2 = st.columns(2)

        with col1:
            st.subheader("🔄 Clone de Fonctionnalité")
            st.info(idea['competitive_clone'])

            st.subheader("🎯 Adaptation Niche")
            st.success(idea['niche_adaptation'])

        with col2:
            st.subheader("💰 Modèle de Revenus")
            st.write(idea['revenue_model'])

            st.metric("Potentiel ARR", idea['arr_estimate'])

    # Section données de marché
    if 'market_research' in enriched_saas:
        st.header("📊 Données de Marché")

        market = enriched_saas['market_research']['market_size']

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric(
                "Marché Actuel",
                market['current_value']
            )

        with col2:
            st.metric(
                "Projection 2030",
                market['projected_value']
            )

        with col3:
            st.metric(
                "Croissance (CAGR)",
                market['cagr']
            )

    # Section concurrents
    if 'competition_intelligence' in enriched_saas:
        st.header("🏢 Analyse Concurrentielle")

        competitors = enriched_saas['competition_intelligence']['top_5_competitors']

        # Afficher top 3 concurrents
        for i, comp in enumerate(competitors[:3]):
            with st.expander(f"#{comp['rank']} - {comp['name']} - {comp['pricing']}"):
                col1, col2 = st.columns(2)

                with col1:
                    st.write("**Description:**")
                    st.write(comp['description'])
                    st.write(f"**CA Estimé:** {comp['ca_estime']}")

                with col2:
                    st.write("**Points Forts:**")
                    for point in comp['points_forts']:
                        st.write(f"• {point}")

                    st.write("**Points Faibles:**")
                    for point in comp['points_faibles']:
                        st.write(f"• {point}")

        # Opportunité niche
        niche_opp = enriched_saas['competition_intelligence']['niche_opportunite']
        st.subheader("🎯 Opportunité Niche Identifiée")
        st.warning(niche_opp)

        # Positionnement recommandé
        positioning = enriched_saas['competition_intelligence']['positionnement_recommande']
        st.subheader("🏆 Positionnement Recommandé")
        st.success(positioning)

    # Section recommandations
    st.header("💡 Pourquoi Cette Idée ?")

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("✅ Points Forts")
        st.success("• Clone d'une fonctionnalité validée (ElevenLabs)")
        st.success("• Marché niche avec besoins spécifiques")
        st.success("• Faible concurrence directe")
        st.success("• Modèle de revenus récurrent")

    with col2:
        st.subheader("🎯 Prochaines Étapes")
        st.info("1. Valider l'intérêt avec 10 vétérinaires")
        st.info("2. Créer un MVP avec 3 templates de messages")
        st.info("3. Tester l'intégration avec un standard téléphonique")
        st.info("4. Développer la bibliothèque de scripts métiers")

else:
    st.error("Aucune donnée business trouvée. Lancez d'abord `python mvp_niche_agent.py`")

# Footer
st.markdown("---")
st.markdown(
    f"""
    <div style='text-align: center; color: #666; font-size: 14px;'>
        🤖 Idée générée automatiquement par IA •
        📅 Dernière mise à jour: {datetime.now().strftime("%d/%m/%Y %H:%M")} •
        📊 Basé sur analyse concurrentielle réelle
    </div>
    """,
    unsafe_allow_html=True
)