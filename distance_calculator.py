#!/usr/bin/env python3
"""
Restoran Uzaklık Hesaplayıcı - Python Backend
Mor-Sarı temalı restoran bulucu için backend API
"""

from flask import Flask, request, jsonify, render_template_string
from flask_cors import CORS
import math
import json
from datetime import datetime

app = Flask(__name__)
CORS(app)

# Örnek restoran veritabanı
RESTAURANTS_DB = [
    {
        "id": 1,
        "name": "Sultanahmet Köftecisi",
        "cuisine": "turkish",
        "lat": 41.0058,
        "lng": 28.9784,
        "rating": 4.5,
        "phone": "0212 123 45 67",
        "address": "Sultanahmet, İstanbul",
        "opening_hours": "09:00-22:00",
        "price_range": "$$"
    },
    {
        "id": 2,
        "name": "Pizza Palace",
        "cuisine": "italian",
        "lat": 41.0082,
        "lng": 28.9800,
        "rating": 4.2,
        "phone": "0212 234 56 78",
        "address": "Beyoğlu, İstanbul",
        "opening_hours": "11:00-23:00",
        "price_range": "$$$"
    },
    {
        "id": 3,
        "name": "Dragon Wok",
        "cuisine": "chinese",
        "lat": 41.0100,
        "lng": 28.9750,
        "rating": 4.0,
        "phone": "0212 345 67 89",
        "address": "Şişli, İstanbul",
        "opening_hours": "12:00-24:00",
        "price_range": "$$"
    },
    {
        "id": 4,
        "name": "Burger Express",
        "cuisine": "fast-food",
        "lat": 41.0120,
        "lng": 28.9820,
        "rating": 3.8,
        "phone": "0212 456 78 90",
        "address": "Taksim, İstanbul",
        "opening_hours": "24/7",
        "price_range": "$"
    },
    {
        "id": 5,
        "name": "Pandeli Restaurant",
        "cuisine": "turkish",
        "lat": 41.0170,
        "lng": 28.9700,
        "rating": 4.7,
        "phone": "0212 567 89 01",
        "address": "Eminönü, İstanbul",
        "opening_hours": "12:00-22:00",
        "price_range": "$$$$"
    },
    {
        "id": 6,
        "name": "Spaghetteria Milano",
        "cuisine": "italian",
        "lat": 41.0050,
        "lng": 28.9850,
        "rating": 4.3,
        "phone": "0212 678 90 12",
        "address": "Karaköy, İstanbul",
        "opening_hours": "18:00-01:00",
        "price_range": "$$$"
    },
    {
        "id": 7,
        "name": "Çiya Sofrası",
        "cuisine": "turkish",
        "lat": 40.9925,
        "lng": 29.0275,
        "rating": 4.6,
        "phone": "0216 330 30 90",
        "address": "Kadıköy, İstanbul",
        "opening_hours": "11:00-22:00",
        "price_range": "$$"
    },
    {
        "id": 8,
        "name": "Sushi Tokyo",
        "cuisine": "japanese",
        "lat": 41.0080,
        "lng": 28.9790,
        "rating": 4.4,
        "phone": "0212 789 01 23",
        "address": "Nişantaşı, İstanbul",
        "opening_hours": "17:00-24:00",
        "price_range": "$$$$"
    }
]

def calculate_distance(lat1, lon1, lat2, lon2):
    """
    Haversine formülü kullanarak iki nokta arasındaki uzaklığı hesaplar
    """
    # Dünya'nın yarıçapı (km)
    R = 6371.0
    
    # Koordinatları radyana çevir
    lat1_rad = math.radians(lat1)
    lon1_rad = math.radians(lon1)
    lat2_rad = math.radians(lat2)
    lon2_rad = math.radians(lon2)
    
    # Farkları hesapla
    dlat = lat2_rad - lat1_rad
    dlon = lon2_rad - lon1_rad
    
    # Haversine formülü
    a = math.sin(dlat / 2)**2 + math.cos(lat1_rad) * math.cos(lat2_rad) * math.sin(dlon / 2)**2
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
    
    # Uzaklık
    distance = R * c
    return round(distance, 2)

@app.route('/')
def home():
    """Ana sayfa"""
    return """
    <h1 style="color: #8B5CF6; text-align: center; font-family: Arial;">
        🍽️ Restoran Uzaklık Hesaplayıcı API
    </h1>
    <div style="max-width: 800px; margin: 0 auto; padding: 20px; font-family: Arial;">
        <h2 style="color: #FCD34D;">Mevcut Endpoints:</h2>
        <ul style="background: #EDE9FE; padding: 20px; border-radius: 10px;">
            <li><strong>GET /api/restaurants</strong> - Tüm restoranları listele</li>
            <li><strong>POST /api/calculate-distances</strong> - Uzaklıkları hesapla</li>
            <li><strong>GET /api/restaurants/nearby</strong> - Yakındaki restoranları bul</li>
            <li><strong>GET /api/restaurants/cuisine/{cuisine}</strong> - Mutfak türüne göre filtrele</li>
        </ul>
        
        <h3 style="color: #8B5CF6;">Örnek Kullanım:</h3>
        <pre style="background: #1F2937; color: #FCD34D; padding: 15px; border-radius: 5px;">
POST /api/calculate-distances
{
    "user_lat": 41.0082,
    "user_lng": 28.9784
}
        </pre>
    </div>
    """

@app.route('/api/restaurants', methods=['GET'])
def get_restaurants():
    """Tüm restoranları döndür"""
    try:
        return jsonify({
            "success": True,
            "data": RESTAURANTS_DB,
            "count": len(RESTAURANTS_DB),
            "timestamp": datetime.now().isoformat()
        })
    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500

@app.route('/api/calculate-distances', methods=['POST'])
def calculate_distances():
    """Kullanıcı konumuna göre tüm restoranların uzaklıklarını hesapla"""
    try:
        data = request.get_json()
        
        if not data or 'user_lat' not in data or 'user_lng' not in data:
            return jsonify({
                "success": False,
                "error": "user_lat ve user_lng parametreleri gerekli"
            }), 400
        
        user_lat = float(data['user_lat'])
        user_lng = float(data['user_lng'])
        
        # Her restoran için uzaklık hesapla
        restaurants_with_distance = []
        for restaurant in RESTAURANTS_DB:
            distance = calculate_distance(
                user_lat, user_lng,
                restaurant['lat'], restaurant['lng']
            )
            
            restaurant_copy = restaurant.copy()
            restaurant_copy['distance'] = distance
            restaurants_with_distance.append(restaurant_copy)
        
        # Uzaklığa göre sırala
        restaurants_with_distance.sort(key=lambda x: x['distance'])
        
        return jsonify({
            "success": True,
            "data": restaurants_with_distance,
            "user_location": {
                "lat": user_lat,
                "lng": user_lng
            },
            "count": len(restaurants_with_distance),
            "timestamp": datetime.now().isoformat()
        })
        
    except ValueError:
        return jsonify({
            "success": False,
            "error": "Geçersiz koordinat değerleri"
        }), 400
    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500

@app.route('/api/restaurants/nearby', methods=['GET'])
def get_nearby_restaurants():
    """Belirli bir yarıçap içindeki restoranları bul"""
    try:
        user_lat = float(request.args.get('lat', 0))
        user_lng = float(request.args.get('lng', 0))
        radius = float(request.args.get('radius', 5))  # Varsayılan 5km
        
        if user_lat == 0 or user_lng == 0:
            return jsonify({
                "success": False,
                "error": "lat ve lng parametreleri gerekli"
            }), 400
        
        nearby_restaurants = []
        for restaurant in RESTAURANTS_DB:
            distance = calculate_distance(
                user_lat, user_lng,
                restaurant['lat'], restaurant['lng']
            )
            
            if distance <= radius:
                restaurant_copy = restaurant.copy()
                restaurant_copy['distance'] = distance
                nearby_restaurants.append(restaurant_copy)
        
        # Uzaklığa göre sırala
        nearby_restaurants.sort(key=lambda x: x['distance'])
        
        return jsonify({
            "success": True,
            "data": nearby_restaurants,
            "search_params": {
                "lat": user_lat,
                "lng": user_lng,
                "radius": radius
            },
            "count": len(nearby_restaurants),
            "timestamp": datetime.now().isoformat()
        })
        
    except ValueError:
        return jsonify({
            "success": False,
            "error": "Geçersiz parametre değerleri"
        }), 400
    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500

@app.route('/api/restaurants/cuisine/<cuisine_type>', methods=['GET'])
def get_restaurants_by_cuisine(cuisine_type):
    """Mutfak türüne göre restoranları filtrele"""
    try:
        filtered_restaurants = [
            restaurant for restaurant in RESTAURANTS_DB 
            if restaurant['cuisine'].lower() == cuisine_type.lower()
        ]
        
        return jsonify({
            "success": True,
            "data": filtered_restaurants,
            "cuisine_type": cuisine_type,
            "count": len(filtered_restaurants),
            "timestamp": datetime.now().isoformat()
        })
        
    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500

@app.route('/api/restaurant/<int:restaurant_id>', methods=['GET'])
def get_restaurant_details(restaurant_id):
    """Belirli bir restoranın detaylarını getir"""
    try:
        restaurant = next(
            (r for r in RESTAURANTS_DB if r['id'] == restaurant_id), 
            None
        )
        
        if not restaurant:
            return jsonify({
                "success": False,
                "error": "Restoran bulunamadı"
            }), 404
        
        return jsonify({
            "success": True,
            "data": restaurant,
            "timestamp": datetime.now().isoformat()
        })
        
    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500

@app.route('/api/stats', methods=['GET'])
def get_statistics():
    """Restoran istatistiklerini döndür"""
    try:
        cuisines = {}
        total_rating = 0
        
        for restaurant in RESTAURANTS_DB:
            cuisine = restaurant['cuisine']
            cuisines[cuisine] = cuisines.get(cuisine, 0) + 1
            total_rating += restaurant['rating']
        
        avg_rating = round(total_rating / len(RESTAURANTS_DB), 2)
        
        return jsonify({
            "success": True,
            "data": {
                "total_restaurants": len(RESTAURANTS_DB),
                "cuisines": cuisines,
                "average_rating": avg_rating,
                "top_rated": max(RESTAURANTS_DB, key=lambda x: x['rating'])
            },
            "timestamp": datetime.now().isoformat()
        })
        
    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500

@app.errorhandler(404)
def not_found(error):
    return jsonify({
        "success": False,
        "error": "Endpoint bulunamadı"
    }), 404

@app.errorhandler(500)
def internal_error(error):
    return jsonify({
        "success": False,
        "error": "Sunucu hatası"
    }), 500

if __name__ == '__main__':
    print("🍽️ Restoran Uzaklık Hesaplayıcı API Başlatılıyor...")
    print("📍 Mor-Sarı temalı restoran bulucu backend servisi")
    print("🌐 http://localhost:5000 adresinde çalışacak")
    print("📚 API dokümantasyonu: http://localhost:5000")
    
    app.run(debug=True, host='0.0.0.0', port=5000)