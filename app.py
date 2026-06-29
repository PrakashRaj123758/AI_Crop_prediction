from flask import Flask, render_template, request, jsonify
from pyswip import Prolog
import joblib
import numpy as np
import pandas as pd
import os

app = Flask(__name__)

# Load Prolog file
prolog = Prolog()
prolog.consult("crop_rules.pl")

# Load ML Models
rf_model = None
soil_encoder = None
if os.path.exists("rf_model.pkl") and os.path.exists("soil_encoder.pkl"):
    rf_model = joblib.load("rf_model.pkl")
    soil_encoder = joblib.load("soil_encoder.pkl")


GROWING_TIPS = {
    'rice': '1. Prepare land by puddling. 2. Keep the field flooded during early stages (continuous irrigation). 3. Apply nitrogen in splits.',
    'groundnut': '1. Ensure loose, well-drained soil. 2. Sow seeds 5cm deep. 3. Avoid waterlogging during flowering. 4. Harvest when leaves turn yellow.',
    'wheat': '1. Sow seeds 3-5cm deep. 2. Irrigate at critical stages (crown root initiation, flowering). 3. Apply balanced N-P-K.',
    'maize': '1. Sow in rows with adequate spacing. 2. Ensure good drainage. 3. Control weeds early. 4. Top dress with Nitrogen.',
    'cotton': '1. Deep plow for root penetration. 2. Sow after last frost. 3. Defoliate before harvest if needed.',
    'sugarcane': '1. Plant setts 10-15cm deep. 2. Earth up soil around base regularly. 3. Irrigate heavily and frequently.',
    'jute': '1. Broadcast seeds in fine seedbed. 2. Weed 2-3 times. 3. Harvest at early pod stage. 4. Steep in water for retting.',
    'bajra': '1. Sow in shallow furrows. 2. Thin plants after 2 weeks. 3. Requires minimal irrigation. 4. Harvest when grain hardens.',
    'barley': '1. Sow early in the season. 2. Avoid waterlogged fields. 3. Irrigate 2-3 times only. 4. Harvest when ears droop.',
    'ragi': '1. Transplant seedlings or broadcast. 2. Weed thoroughly. 3. Needs very little water. 4. Harvest earheads when dry.'
}

CROP_DETAILS = {
    'rice': 'Rice is a staple food for more than half of the world\'s population. It is a cereal grain belonging to the grass species Oryza sativa. It requires high temperature and high humidity to grow optimally.',
    'groundnut': 'Groundnut, also known as peanut, is a legume crop grown mainly for its edible seeds. It is an important source of protein and oil.',
    'wheat': 'Wheat is a grass widely cultivated for its seed, a cereal grain that is a worldwide staple food. It thrives in moderate climates with well-distributed rainfall.',
    'maize': 'Maize, or corn, is a cereal grain that is widely cultivated globally. It is a versatile crop used for human consumption, animal feed, and industrial products.',
    'cotton': 'Cotton is a soft, fluffy staple fiber that grows in a boll, or protective case, around the seeds of the cotton plants. It is primarily grown for textile manufacturing.',
    'sugarcane': 'Sugarcane is a tall, perennial grass used primarily for sugar production. It requires a tropical or subtropical climate with abundant water.',
    'jute': 'Jute is a long, soft, shiny bast fiber that can be spun into coarse, strong threads. It is an environmentally friendly fiber requiring hot and humid conditions.',
    'bajra': 'Bajra, or pearl millet, is a widely grown type of millet. It is known for its high nutritional value and ability to grow in arid and semi-arid regions.',
    'barley': 'Barley is a major cereal grain used largely for animal fodder, as a source of fermentable material for beer, and in various health foods.',
    'ragi': 'Ragi, or finger millet, is a robust crop cultivated mainly in arid areas. It is highly nutritious and known for its high calcium content.'
}

MARKET_ANALYSIS = {
    'rice': 'High Demand (Global Staple). Strong export potential. Market prices relatively stable.',
    'groundnut': 'Medium-High Demand. Driven by edible oil and snack markets. Good cash crop.',
    'wheat': 'High Demand. Global staple food. Prices subject to international market fluctuations.',
    'maize': 'Very High Demand. Used for food, feed, and industrial processing. Reliable market.',
    'cotton': 'High Demand (Textile Industry). Cash crop with prices linked to global fashion and textile demands.',
    'sugarcane': 'High Demand. Driven by sugar and ethanol production. Often tied to mill contracts.',
    'jute': 'Medium Demand. Niche market for eco-friendly packaging and textiles. Seasonal fluctuations.',
    'bajra': 'Growing Demand. Rising popularity as a health food and climate-resilient crop.',
    'barley': 'Medium-High Demand. Driven by malting, brewing industries, and animal feed.',
    'ragi': 'Growing Demand. Extremely high nutritional value driving urban consumer demand.'
}

PLANTING_SEASON = {
    'rice': 'Kharif (Monsoon) - Sown June/July, Harvested Nov/Dec.',
    'groundnut': 'Kharif (Monsoon) or Rabi (Winter) depending on region.',
    'wheat': 'Rabi (Winter) - Sown Oct/Nov, Harvested March/April.',
    'maize': 'Can be grown in Kharif, Rabi, and Zaid (Summer) seasons.',
    'cotton': 'Kharif (Monsoon) - Sown April to July depending on the zone.',
    'sugarcane': 'Planted in Spring (Feb/Mar) or Autumn (Sep/Oct). Long duration crop (10-18 months).',
    'jute': 'Zaid/Kharif - Sown March/April, Harvested July/August.',
    'bajra': 'Kharif (Monsoon) - Sown June/July, Harvested Sep/Oct.',
    'barley': 'Rabi (Winter) - Sown Oct/Nov, Harvested March/April.',
    'ragi': 'Kharif (Monsoon) - Sown June/July, or summer in irrigated areas.'
}

PEST_MANAGEMENT = {
    'rice': 'Susceptible to Stem Borer and Blast disease. Use resistant varieties and integrated pest management.',
    'groundnut': 'Watch for Tikka disease and Aphids. Seed treatment and timely fungicide application crucial.',
    'wheat': 'Rust diseases (Yellow/Brown) are common. Aphids can also be a problem. Use rust-resistant seeds.',
    'maize': 'Fall Armyworm is a major threat. Monitor fields regularly and use biocontrols or recommended pesticides.',
    'cotton': 'Bollworms (Pink/Spotted) and Whitefly. Bt Cotton provides resistance. Regular scouting required.',
    'sugarcane': 'Red rot and early shoot borer. Use healthy setts for planting and ensure proper drainage.',
    'jute': 'Stem rot and Jute hairy caterpillar. Crop rotation and timely pesticide application.',
    'bajra': 'Ergot and Downy Mildew. Use certified disease-free seeds and ensure good drainage.',
    'barley': 'Loose smut and aphids. Seed treatment is highly effective.',
    'ragi': 'Blast disease. Relatively pest-resistant compared to other cereals. Good weed management needed.'
}

WATER_REQUIREMENTS = {
    'rice': 'Very High (900-2500 mm). Requires standing water during most of its growth.',
    'groundnut': 'Medium (500-700 mm). Sensitive to water stress during flowering and pod development.',
    'wheat': 'Medium (450-650 mm). Critical watering stages: Crown root initiation and flowering.',
    'maize': 'Medium-High (500-800 mm). Sensitive to waterlogging but needs adequate moisture at tasseling.',
    'cotton': 'Medium (700-1200 mm). Requires dry weather during boll bursting.',
    'sugarcane': 'High (1500-2500 mm). Needs frequent irrigation throughout its long growing period.',
    'jute': 'High (1500-2000 mm). Requires plenty of water, especially for retting post-harvest.',
    'bajra': 'Low (250-350 mm). Highly drought-tolerant.',
    'barley': 'Medium-Low (300-400 mm). Can survive on less water than wheat.',
    'ragi': 'Low-Medium (350-500 mm). Hardier and more drought-resistant than most cereals.'
}

CROP_THRESHOLDS = {
    'rice': 'Optimal Rule: Temp 20-35°C, Hum >70%, Rain >100mm, pH 5.5-7.0, N>50.',
    'groundnut': 'Optimal Rule: Temp 25-35°C, Hum >40%, Rain 50-100mm, pH 6.0-6.5, P>40.',
    'wheat': 'Optimal Rule: Temp 15-25°C, Hum >50%, Rain 40-80mm, pH 6.0-7.5, N>40, P>40.',
    'maize': 'Optimal Rule: Temp 18-30°C, Hum >50%, Rain 60-120mm, pH 5.8-7.0, N>60.',
    'cotton': 'Optimal Rule: Temp 21-32°C, Hum >50%, Rain 70-110mm, pH 5.8-8.0.',
    'sugarcane': 'Optimal Rule: Temp 20-35°C, Hum >60%, Rain 150-250mm, pH 6.5-7.5, High N-P-K.',
    'jute': 'Optimal Rule: Temp 25-35°C, Hum >70%, Rain 150-250mm, pH 6.0-7.5, N>60.',
    'bajra': 'Optimal Rule: Temp 25-35°C, Hum >30%, Rain 20-60mm, pH 5.5-8.0, Low Nutrients.',
    'barley': 'Optimal Rule: Temp 10-20°C, Hum >40%, Rain 20-50mm, pH 6.0-8.0.',
    'ragi': 'Optimal Rule: Temp 20-30°C, Hum >40%, Rain 50-100mm, pH 5.5-7.0.'
}

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    data = request.json

    temperature = int(data['temperature'])
    rainfall = int(data['rainfall'])
    ph_level = float(data['ph_level'])
    nitrogen = int(data['nitrogen'])
    phosphorus = int(data['phosphorus'])
    potassium = int(data['potassium'])
    humidity = int(data['humidity'])
    soil = data['soil']

    query = f"recommend_crop({nitrogen}, {phosphorus}, {potassium}, {temperature}, {humidity}, {rainfall}, {ph_level}, '{soil}', Crop)"
    result = list(prolog.query(query))

    if result:
        import random
        crop = result[0]['Crop']
        tips = GROWING_TIPS.get(crop, 'General tips: Ensure adequate sunlight and monitor soil moisture.')
        details = CROP_DETAILS.get(crop, 'Detailed information is not available for this crop.')
        market = MARKET_ANALYSIS.get(crop, 'Market data unavailable.')
        season = PLANTING_SEASON.get(crop, 'Seasonal data unavailable.')
        pest = PEST_MANAGEMENT.get(crop, 'Pest data unavailable.')
        water = WATER_REQUIREMENTS.get(crop, 'Water requirements unavailable.')
        
        # Detailed Reasoning Explanation
        rule_desc = CROP_THRESHOLDS.get(crop, '')
        reasoning = f"""
        <div style="font-size: 14px; line-height: 1.5;">
            {crop.capitalize()} grows exceptionally well in your <strong>{soil.capitalize()} soil</strong> which pairs perfectly with the provided climate.
            <ul style="margin-top: 8px; padding-left: 20px; color: var(--text-main);">
                <li><strong>Temperature:</strong> {temperature}°C supports optimal enzymatic activity.</li>
                <li><strong>Rainfall & Moisture:</strong> {rainfall}mm rain and {humidity}% humidity meet its exact hydration requirements.</li>
                <li><strong>Soil Health:</strong> A pH of {ph_level} ensures nutrient availability.</li>
            </ul>
        </div>
        """
        ideal_conditions = rule_desc
        
        # Calculate mock score
        base_score = 85 + (len(crop) % 10)
        score = min(99, base_score + random.randint(0, 5))
        
        # Rule Chaining: Get fertilizer
        fert_query = f"recommend_fertilizer({crop}, '{soil}', Fertilizer)"
        fert_result = list(prolog.query(fert_query))
        fertilizer = fert_result[0]['Fertilizer'] if fert_result else 'Standard NPK 10-10-10'
    else:
        if rf_model is not None and soil_encoder is not None:
            try:
                # Prepare features for the ML model
                soil_encoded = soil_encoder.transform([soil])[0]
                features = pd.DataFrame([[nitrogen, phosphorus, potassium, temperature, humidity, rainfall, ph_level, soil_encoded]], 
                                        columns=['N', 'P', 'K', 'T', 'H', 'R', 'PH', 'Soil_Encoded'])
                
                # Predict
                probabilities = rf_model.predict_proba(features)[0]
                max_prob_index = np.argmax(probabilities)
                ml_crop = rf_model.classes_[max_prob_index]
                confidence = int(probabilities[max_prob_index] * 100)
                
                crop = ml_crop
                tips = GROWING_TIPS.get(crop, 'General tips: Ensure adequate sunlight and monitor soil moisture.')
                details = CROP_DETAILS.get(crop, 'Detailed information is not available for this crop.')
                market = MARKET_ANALYSIS.get(crop, 'Market data unavailable.')
                season = PLANTING_SEASON.get(crop, 'Seasonal data unavailable.')
                pest = PEST_MANAGEMENT.get(crop, 'Pest data unavailable.')
                water = WATER_REQUIREMENTS.get(crop, 'Water requirements unavailable.')
                
                # Fallback Reasoning
                rule_desc = CROP_THRESHOLDS.get(crop, '')
                reasoning = f"""
                <div style="font-size: 14px; line-height: 1.5;">
                    <span style="color: #ff9800; font-weight: bold; border: 1px solid #ff9800; padding: 2px 6px; border-radius: 4px; margin-bottom: 8px; display: inline-block;">ML Prediction (Edge Case)</span><br>
                    Your parameters did not perfectly match our standard logic gates. However, our AI model has analyzed the closest ecosystem patterns and predicts <strong>{crop.capitalize()}</strong> with <strong>{confidence}% confidence</strong>.
                </div>
                """
                ideal_conditions = rule_desc
                score = confidence
                
                # Rule Chaining: Get fertilizer
                fert_query = f"recommend_fertilizer({crop}, '{soil}', Fertilizer)"
                fert_result = list(prolog.query(fert_query))
                fertilizer = fert_result[0]['Fertilizer'] if fert_result else 'Standard NPK 10-10-10'
                
            except Exception as e:
                print(f"ML Fallback Error: {e}")
                crop = 'No suitable crop found'
                tips = 'Please adjust the parameters or consult a local agricultural expert.'
                details = 'N/A'
                market = 'N/A'
                season = 'N/A'
                pest = 'N/A'
                water = 'N/A'
                reasoning = f"No crop matched the specific combination. ML Fallback failed."
                ideal_conditions = 'N/A'
                fertilizer = 'N/A'
                score = 0
        else:
            crop = 'No suitable crop found'
            tips = 'Please adjust the parameters or consult a local agricultural expert.'
            details = 'N/A'
            market = 'N/A'
            season = 'N/A'
            pest = 'N/A'
            water = 'N/A'
            reasoning = f"No crop matched the specific combination of Temp: {temperature}°C, Rain: {rainfall}mm, pH: {ph_level}, and {soil.capitalize()} soil."
            ideal_conditions = 'N/A'
            fertilizer = 'N/A'
            score = 0

    return jsonify({
        'recommended_crop': crop,
        'how_to_grow': tips,
        'fertilizer': fertilizer,
        'details': details,
        'reasoning': reasoning,
        'ideal_conditions': ideal_conditions,
        'market_analysis': market,
        'planting_season': season,
        'pest_management': pest,
        'water_requirements': water,
        'ecosystem_score': score
    })

if __name__ == '__main__':
    app.run(debug=True)
