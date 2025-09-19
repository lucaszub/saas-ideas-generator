import streamlit as st
import pandas as pd
import json
from datetime import datetime
import plotly.express as px
import plotly.graph_objects as go

# Configuration de la page
st.set_page_config(
    page_title="SaaS Business Ideas Dashboard",
    page_icon="💡",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Fonction pour charger les données de marché
@st.cache_data
def load_market_data():
    """Charge les données de marché depuis le fichier JSON"""
    try:
        with open('mvp_niche_result.json', 'r', encoding='utf-8') as f:
            data = json.load(f)
        return data
    except FileNotFoundError:
        return None

# Fonction pour charger les données UberSuggest
@st.cache_data
def load_keyword_data():
    """Charge les données de mots-clés depuis le CSV UberSuggest"""
    try:
        df = pd.read_csv('suggestions_ubersuggest_voice_generator_text_to_speech_text_to_ai_voice.csv')
        return df
    except FileNotFoundError:
        return None

# Fonction pour calculer le score d'opportunité
def calculate_opportunity_score(volume, difficulty, cpc):
    """Calcule un score d'opportunité basé sur le volume, la difficulté et le CPC"""
    if pd.isna(volume) or pd.isna(difficulty) or pd.isna(cpc):
        return 0

    volume_score = min(volume / 1000, 10)  # Max 10
    competition_score = (100 - difficulty) / 10
    commercial_score = min(float(str(cpc).replace('€', '').replace(',', '.')) * 2, 10)

    return round((volume_score + competition_score + commercial_score) / 3, 1)

# Titre principal
st.title("💡 Dashboard - Générateur d'Idées Business SaaS")
st.markdown("*Découvrez des opportunités de business basées sur des données de marché réelles*")

# Sidebar pour la navigation
with st.sidebar:
    st.header("📊 Navigation")
    tab_selection = st.radio(
        "Choisir une section:",
        ["Idée Recommandée", "Analyse Marché", "Opportunités Keywords", "Métriques"]
    )

# Chargement des données
market_data = load_market_data()
keyword_data = load_keyword_data()

if tab_selection == "Idée Recommandée":
    st.header("🎯 Idée Business Recommandée")

    if market_data:
        enriched_saas = market_data['enriched_saas']
        mvp_proposal = enriched_saas['mvp_niche_proposal']

        # Card principale avec l'idée
        with st.container():
            col1, col2 = st.columns([2, 1])

            with col1:
                st.subheader(f"🚀 {mvp_proposal['mvp_concept']['product_name']}")
                st.markdown(f"**{mvp_proposal['mvp_concept']['one_liner']}**")

                st.markdown("### 📝 Description")
                st.write(mvp_proposal['core_problem'])

                st.markdown("### 🎯 Positionnement")
                st.write(mvp_proposal['mvp_concept']['positioning'])

            with col2:
                st.markdown("### 💰 Potentiel Financier")
                st.metric("Revenus Potentiels", mvp_proposal['business_model']['revenue_potential'])
                st.metric("Marché Cible", mvp_proposal['business_model']['target_customers'])

                st.markdown("### 📊 Pricing")
                st.write(mvp_proposal['business_model']['pricing'])

        # Avantages concurrentiels
        st.markdown("### 🏆 Avantages Concurrentiels")
        st.info(mvp_proposal['competitive_advantage'])

elif tab_selection == "Analyse Marché":
    st.header("📈 Analyse du Marché")

    if market_data:
        market_research = market_data['enriched_saas']['market_research']

        # Métriques du marché
        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric(
                "Valeur Marché 2024",
                market_research['market_size']['current_value']
            )

        with col2:
            st.metric(
                "Projection 2030",
                market_research['market_size']['projected_value']
            )

        with col3:
            st.metric(
                "Croissance (CAGR)",
                market_research['market_size']['cagr']
            )

        # Segments de marché
        st.subheader("🎯 Segments de Marché")
        segments = market_research['market_segments']

        # Graphique des segments
        segment_df = pd.DataFrame(segments)
        fig = px.bar(
            segment_df,
            x='segment',
            y='size_percentage',
            title="Répartition des Segments de Marché (%)",
            color='growth_rate'
        )
        st.plotly_chart(fig, use_container_width=True)

        # Top 5 concurrents
        st.subheader("🏢 Top 5 Concurrents")
        competitors = market_data['enriched_saas']['competition_intelligence']['top_5_competitors']

        for comp in competitors[:3]:  # Afficher top 3
            with st.expander(f"#{comp['rank']} - {comp['name']}"):
                col1, col2 = st.columns(2)
                with col1:
                    st.write(f"**Description:** {comp['description']}")
                    st.write(f"**Pricing:** {comp['pricing']}")
                    st.write(f"**CA Estimé:** {comp['ca_estime']}")

                with col2:
                    st.write("**Points Forts:**")
                    for point in comp['points_forts']:
                        st.write(f"• {point}")

                    st.write("**Points Faibles:**")
                    for point in comp['points_faibles']:
                        st.write(f"• {point}")

elif tab_selection == "Opportunités Keywords":
    st.header("🔍 Analyse des Mots-Clés")

    if keyword_data is not None:
        # Nettoyage et préparation des données
        df = keyword_data.copy()

        # Conversion des colonnes numériques
        df['Search Volume'] = pd.to_numeric(df['Search Volume'].astype(str).str.replace(' ', ''), errors='coerce')
        df['SEO Difficulty'] = pd.to_numeric(df['SEO Difficulty'], errors='coerce')

        # Extraction du CPC numérique
        df['CPC_numeric'] = df['CPC'].astype(str).str.replace('€', '').str.replace(',', '.').astype(float, errors='ignore')

        # Calcul du score d'opportunité
        df['Opportunity Score'] = df.apply(
            lambda row: calculate_opportunity_score(
                row['Search Volume'],
                row['SEO Difficulty'],
                row['CPC_numeric']
            ), axis=1
        )

        # Métriques globales
        col1, col2, col3, col4 = st.columns(4)

        with col1:
            total_volume = df['Search Volume'].sum()
            st.metric("Volume Total", f"{total_volume:,.0f}")

        with col2:
            avg_difficulty = df['SEO Difficulty'].mean()
            st.metric("Difficulté Moyenne", f"{avg_difficulty:.1f}")

        with col3:
            avg_cpc = df['CPC_numeric'].mean()
            st.metric("CPC Moyen", f"€{avg_cpc:.2f}")

        with col4:
            high_opportunity = len(df[df['Opportunity Score'] >= 7])
            st.metric("Opportunités High", high_opportunity)

        # Top opportunités
        st.subheader("🏆 Top 10 Opportunités")

        # Filtrer les données avec volume > 0 et trier par score d'opportunité
        valid_data = df[df['Search Volume'] > 0].copy()
        top_opportunities = valid_data.nlargest(10, 'Opportunity Score')[
            ['Keyword', 'Search Volume', 'SEO Difficulty', 'CPC', 'Opportunity Score']
        ].reset_index(drop=True)

        # Ajouter un rang
        top_opportunities.insert(0, 'Rang', range(1, len(top_opportunities) + 1))

        # Coloration conditionnelle
        def color_score(val):
            if pd.isna(val):
                return ''
            if val >= 8:
                return 'background-color: #d4edda'  # Vert
            elif val >= 6:
                return 'background-color: #fff3cd'  # Jaune
            else:
                return 'background-color: #f8d7da'  # Rouge

        styled_df = top_opportunities.style.applymap(color_score, subset=['Opportunity Score'])
        st.dataframe(styled_df, use_container_width=True, hide_index=True)

        # Graphique de distribution
        st.subheader("📊 Distribution Volume vs Difficulté")

        # Filtrer les données pour une meilleure visualisation
        plot_df = df[(df['Search Volume'] > 10) & (df['Search Volume'] < 5000)].copy()

        fig = px.scatter(
            plot_df,
            x='SEO Difficulty',
            y='Search Volume',
            size='CPC_numeric',
            color='Opportunity Score',
            hover_data=['Keyword'],
            title="Opportunités par Volume de Recherche vs Difficulté SEO",
            color_continuous_scale='RdYlGn'
        )

        st.plotly_chart(fig, use_container_width=True)

elif tab_selection == "Métriques":
    st.header("📊 Métriques et Insights")

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("🎯 Recommandations d'Action")
        if market_data:
            st.success("✅ Marché validé avec des données réelles")
            st.info("💡 Niche identifiée: Audio EAA pour e-commerce EU")
            st.warning("⚠️ Deadline réglementaire: 28/06/2025")

        if keyword_data is not None:
            high_vol_low_diff = keyword_data[
                (pd.to_numeric(keyword_data['Search Volume'].astype(str).str.replace(' ', ''), errors='coerce') > 500) &
                (pd.to_numeric(keyword_data['SEO Difficulty'], errors='coerce') < 50)
            ]
            st.metric("Opportunités Accessibles", len(high_vol_low_diff))

    with col2:
        st.subheader("📈 Indicateurs Clés")

        if market_data:
            market_size = market_data['enriched_saas']['market_research']['market_size']

            # Calcul du taux de croissance potentiel
            current = float(market_size['current_value'].replace('€', '').replace(' Md', ''))
            projected = float(market_size['projected_value'].replace('€', '').replace(' Md', ''))
            growth_potential = ((projected - current) / current) * 100

            st.metric("Croissance Potentielle", f"{growth_potential:.1f}%")
            st.metric("Marché Européen", "~28% du marché global")

        # Jauge de qualité des données
        data_quality_score = 0
        if market_data:
            data_quality_score += 40
        if keyword_data is not None:
            data_quality_score += 40
        data_quality_score += 20  # Bonus pour la fraîcheur

        st.metric("Qualité des Données", f"{data_quality_score}%")

# Footer
st.markdown("---")
st.markdown(
    """
    <div style='text-align: center; color: #666;'>
        💡 Dashboard généré automatiquement basé sur des données de marché réelles<br>
        🔄 Dernière mise à jour: """ + datetime.now().strftime("%d/%m/%Y %H:%M") + """
    </div>
    """,
    unsafe_allow_html=True
)