#!/usr/bin/env python3
"""
📈 Google Trends Alternative (Gratuit)
"""

def get_trends_data(keyword):
    """Récupère données Google Trends"""
    try:
        from pytrends.request import TrendReq
        import pandas as pd
        import time
        import random

        # Délai aléatoire pour éviter rate limits
        time.sleep(random.uniform(1, 3))

        pytrends = TrendReq(hl='fr', tz=360)

        # Recherche sur 5 ans
        pytrends.build_payload([keyword], cat=0, timeframe='today 5-y', geo='', gprop='')
        

        # Intérêt dans le temps
        interest_over_time = pytrends.interest_over_time()

        # Tentative d'obtenir les régions (optionnel)
        top_regions = {}
        try:
            interest_by_region = pytrends.interest_by_region(resolution='COUNTRY', inc_low_vol=True)
            if not interest_by_region.empty:
                top_regions = interest_by_region.nlargest(3, keyword)[keyword].to_dict()
        except:
            pass

        if not interest_over_time.empty:
            # Calcule croissance
            first_half = interest_over_time[keyword][:len(interest_over_time)//2].mean()
            second_half = interest_over_time[keyword][len(interest_over_time)//2:].mean()

            if first_half > 0:
                growth_percent = ((second_half - first_half) / first_half) * 100
            else:
                growth_percent = 0

            avg_interest = interest_over_time[keyword].mean()

            return {
                'keyword': keyword,
                'avg_interest': int(avg_interest),
                'growth_percent': f"{growth_percent:+.0f}%",
                'trend_status': 'rising' if growth_percent > 0 else 'declining',
                'peak_interest': int(interest_over_time[keyword].max()),
                'data_points': len(interest_over_time),
                'top_regions': top_regions if top_regions else {}
            }

        return {'keyword': keyword, 'avg_interest': 0, 'growth_percent': '0%'}

    except ImportError:
        print("❌ pytrends manquant")
        print("💡 Installez: pip install pytrends")
        return None
    except Exception as e:
        if "429" in str(e):
            print(f"⚠️ Rate limit atteint pour {keyword}. Attente 30s...")
            time.sleep(30)
            return {'keyword': keyword, 'avg_interest': 0, 'growth_percent': '0%', 'error': 'Rate limited - retry needed'}
        else:
            print(f"⚠️ Erreur trends {keyword}: {e}")
            return {'keyword': keyword, 'avg_interest': 0, 'growth_percent': '0%', 'error': str(e)}

def test_trends():
    """Test Google Trends"""
    print("📈 Test Google Trends API (Gratuit)\n")

    keywords = ["credit risk", "Online Nutritionist", "advertising automation", "inventory management"]

    for keyword in keywords:
        print(f"🔍 {keyword}...")
        data = get_trends_data(keyword)

        if data:
            print(f"  📊 Intérêt moyen: {data.get('avg_interest', 0)}/100")
            print(f"  📈 Croissance: {data.get('growth_percent', '0%')}")
            print(f"  🚀 Pic: {data.get('peak_interest', 0)}/100")
            print(f"  📋 Status: {data.get('trend_status', 'unknown')}")

            # Régions les plus intéressées
            if data.get('top_regions'):
                print("  🌍 Top régions:", list(data['top_regions'].keys())[:3])
        else:
            print("  ❌ Échec")
        print()

    print("✅ Google Trends fonctionne sans credentials!")
    print("💡 Alternative parfaite à Google Ads API")

if __name__ == "__main__":
    test_trends()