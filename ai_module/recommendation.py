from datetime import datetime


def get_seasonal_recommendations():
    """
    Returns AI-curated crop recommendations and farming advisory
    based on the current agricultural season in India.
    """
    month = datetime.now().month

    if month in [6, 7, 8, 9, 10]:
        season = "Kharif (Monsoon Season)"
        top_crops = [
            {"crop": "Basmati Rice / Paddy", "demand": "Very High", "profit_margin": "35%", "water_need": "High"},
            {"crop": "Soybean", "demand": "High", "profit_margin": "28%", "water_need": "Medium"},
            {"crop": "Cotton", "demand": "High", "profit_margin": "32%", "water_need": "Medium"},
            {"crop": "Maize / Corn", "demand": "Steady", "profit_margin": "24%", "water_need": "Medium"},
            {"crop": "Organic Turmeric", "demand": "Very High", "profit_margin": "45%", "water_need": "Medium-High"},
        ]
        tips = "Focus on proper drainage management and direct-to-buyer advance contracts for paddy and organic turmeric."
    elif month in [11, 12, 1, 2, 3]:
        season = "Rabi (Winter Season)"
        top_crops = [
            {"crop": "Sharbati Wheat", "demand": "Very High", "profit_margin": "30%", "water_need": "Medium"},
            {"crop": "Mustard & Rapeseed", "demand": "High", "profit_margin": "38%", "water_need": "Low-Medium"},
            {"crop": "Chickpeas / Chana", "demand": "High", "profit_margin": "34%", "water_need": "Low"},
            {"crop": "Fresh Green Peas", "demand": "Very High", "profit_margin": "40%", "water_need": "Medium"},
            {"crop": "Shimla Apples & Carrots", "demand": "Surging", "profit_margin": "42%", "water_need": "Medium"},
        ]
        tips = "Winter vegetables and premium wheat command high margins in urban consumer markets. Utilize FarmFusion cold logistics for fresh transport."
    else:
        season = "Zaid (Summer Season)"
        top_crops = [
            {"crop": "Watermelon & Muskmelon", "demand": "Extremely High", "profit_margin": "50%", "water_need": "Medium"},
            {"crop": "Cucumber & Bitter Gourd", "demand": "High", "profit_margin": "36%", "water_need": "Medium"},
            {"crop": "Moong Pulse", "demand": "High", "profit_margin": "30%", "water_need": "Low"},
            {"crop": "Alphonso & Kesar Mangoes", "demand": "Peak Demand", "profit_margin": "60%", "water_need": "Low"},
        ]
        tips = "Summer fruits and quick-turnaround gourd vegetables have rapid daily turnover. Direct delivery provides up to 40% higher realization than wholesale intermediaries."

    return {
        'season': season,
        'top_crops': top_crops,
        'advisory': tips
    }
