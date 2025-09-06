import json
import re
import math

class LocationService:
    def __init__(self):
        # Dubai areas and their coordinates (approximate)
        self.dubai_areas = {
            "downtown dubai": {"lat": 25.1972, "lng": 55.2744, "zone": "central"},
            "dubai marina": {"lat": 25.0657, "lng": 55.1393, "zone": "coastal"},
            "jumeirah beach residence": {"lat": 25.0657, "lng": 55.1393, "zone": "coastal"},
            "jbr": {"lat": 25.0657, "lng": 55.1393, "zone": "coastal"},
            "business bay": {"lat": 25.1898, "lng": 55.2632, "zone": "central"},
            "difc": {"lat": 25.2138, "lng": 55.2821, "zone": "central"},
            "jumeirah": {"lat": 25.2285, "lng": 55.2708, "zone": "coastal"},
            "deira": {"lat": 25.2697, "lng": 55.3094, "zone": "heritage"},
            "bur dubai": {"lat": 25.2632, "lng": 55.2972, "zone": "heritage"},
            "palm jumeirah": {"lat": 25.1124, "lng": 55.1390, "zone": "coastal"},
            "dubai creek": {"lat": 25.2420, "lng": 55.3064, "zone": "heritage"},
            "al barsha": {"lat": 25.1010, "lng": 55.1975, "zone": "residential"},
            "jumeirah lake towers": {"lat": 25.0688, "lng": 55.1411, "zone": "residential"},
            "jlt": {"lat": 25.0688, "lng": 55.1411, "zone": "residential"},
            "motor city": {"lat": 25.0382, "lng": 55.1157, "zone": "residential"},
            "dubai sports city": {"lat": 25.0382, "lng": 55.1157, "zone": "residential"},
            "dubai investment park": {"lat": 25.0264, "lng": 55.1711, "zone": "residential"},
            "arabian ranches": {"lat": 25.0508, "lng": 55.2628, "zone": "residential"},
            "dubai silicon oasis": {"lat": 25.1242, "lng": 55.3785, "zone": "residential"},
            "international city": {"lat": 25.1582, "lng": 55.4041, "zone": "budget"},
            "dubai festival city": {"lat": 25.2219, "lng": 55.3532, "zone": "residential"}
        }
        
        # Nearby landmarks and points of interest
        self.landmarks = {
            "burj khalifa": {"area": "downtown dubai", "category": "attraction"},
            "dubai mall": {"area": "downtown dubai", "category": "shopping"},
            "burj al arab": {"area": "jumeirah", "category": "hotel"},
            "mall of the emirates": {"area": "al barsha", "category": "shopping"},
            "gold souk": {"area": "deira", "category": "shopping"},
            "spice souk": {"area": "deira", "category": "shopping"},
            "dubai marina mall": {"area": "dubai marina", "category": "shopping"},
            "the beach": {"area": "jbr", "category": "entertainment"},
            "la mer": {"area": "jumeirah", "category": "beach"},
            "kite beach": {"area": "jumeirah", "category": "beach"}
        }
        
        # UAE boundaries (approximate)
        self.uae_bounds = {
            "north": 26.1,    # Northern border with Oman
            "south": 22.5,    # Southern border with Saudi Arabia/Oman
            "east": 56.5,     # Eastern border with Oman (Gulf of Oman)
            "west": 51.0      # Western border with Saudi Arabia
        }
        
        # Dubai city center for distance calculations
        self.dubai_center = {"lat": 25.2048, "lng": 55.2708}

    def normalize_location(self, location_text):
        """Normalize location text to match known areas"""
        if not location_text:
            return None
            
        location_lower = location_text.lower().strip()
        
        # Direct match
        if location_lower in self.dubai_areas:
            return location_lower
        
        # Partial match
        for area in self.dubai_areas.keys():
            if location_lower in area or area in location_lower:
                return area
        
        # Check landmarks
        for landmark, info in self.landmarks.items():
            if landmark in location_lower or location_lower in landmark:
                return info["area"]
        
        return location_lower  # Return as-is if no match found
        
    def is_in_uae(self, latitude, longitude):
        """Check if coordinates are within UAE boundaries"""
        if not latitude or not longitude:
            return False
            
        return (self.uae_bounds["south"] <= latitude <= self.uae_bounds["north"] and
                self.uae_bounds["west"] <= longitude <= self.uae_bounds["east"])
    
    def calculate_distance(self, lat1, lng1, lat2, lng2):
        """Calculate distance between two coordinates using Haversine formula"""
        R = 6371  # Earth's radius in kilometers
        
        dlat = math.radians(lat2 - lat1)
        dlng = math.radians(lng2 - lng1)
        
        a = (math.sin(dlat/2) * math.sin(dlat/2) + 
             math.cos(math.radians(lat1)) * math.cos(math.radians(lat2)) * 
             math.sin(dlng/2) * math.sin(dlng/2))
        
        c = 2 * math.atan2(math.sqrt(a), math.sqrt(1-a))
        
        return R * c
    
    def find_nearest_area(self, latitude, longitude):
        """Find the nearest Dubai area to given coordinates"""
        if not self.is_in_uae(latitude, longitude):
            return None, "outside_uae"
        
        nearest_area = None
        min_distance = float('inf')
        
        for area, coords in self.dubai_areas.items():
            distance = self.calculate_distance(
                latitude, longitude, 
                coords["lat"], coords["lng"]
            )
            
            if distance < min_distance:
                min_distance = distance
                nearest_area = area
        
        # If closest area is more than 50km away, user might not be in Dubai
        if min_distance > 50:
            return None, "outside_dubai"
        
        return nearest_area, "in_dubai"
    
    def process_gps_location(self, latitude, longitude):
        """Process GPS coordinates and return location info"""
        try:
            latitude = float(latitude)
            longitude = float(longitude)
        except (ValueError, TypeError):
            return {
                "success": False,
                "error": "Invalid coordinates",
                "area": None,
                "status": "error"
            }
        
        # Check if in UAE
        if not self.is_in_uae(latitude, longitude):
            return {
                "success": False,
                "error": "You appear to be outside the UAE. Dubai recommendations are still available for trip planning!",
                "area": None,
                "status": "outside_uae",
                "coordinates": {"lat": latitude, "lng": longitude}
            }
        
        # Find nearest Dubai area
        nearest_area, status = self.find_nearest_area(latitude, longitude)
        
        if status == "outside_dubai":
            return {
                "success": False,
                "error": "You appear to be in UAE but not in Dubai. I can still provide Dubai information for your visit!",
                "area": None,
                "status": "outside_dubai",
                "coordinates": {"lat": latitude, "lng": longitude}
            }
        
        return {
            "success": True,
            "area": nearest_area,
            "status": "in_dubai",
            "coordinates": {"lat": latitude, "lng": longitude},
            "distance_to_center": self.calculate_distance(
                latitude, longitude,
                self.dubai_center["lat"], self.dubai_center["lng"]
            )
        }

    def get_area_info(self, location):
        """Get information about a specific area"""
        normalized_location = self.normalize_location(location)
        
        if not normalized_location or normalized_location not in self.dubai_areas:
            return None
        
        area_data = self.dubai_areas[normalized_location]
        
        return {
            "name": normalized_location.title(),
            "zone": area_data["zone"],
            "coordinates": {"lat": area_data["lat"], "lng": area_data["lng"]},
            "nearby_areas": self.get_nearby_areas(normalized_location)
        }

    def get_nearby_areas(self, location, radius_km=5):
        """Get areas near the specified location"""
        normalized_location = self.normalize_location(location)
        
        if not normalized_location or normalized_location not in self.dubai_areas:
            return []
        
        current_coords = self.dubai_areas[normalized_location]
        nearby = []
        
        for area, coords in self.dubai_areas.items():
            if area != normalized_location:
                # Simple distance calculation (approximate)
                lat_diff = abs(coords["lat"] - current_coords["lat"])
                lng_diff = abs(coords["lng"] - current_coords["lng"])
                
                # Rough approximation: 1 degree ≈ 111 km
                distance = ((lat_diff * 111) ** 2 + (lng_diff * 111) ** 2) ** 0.5
                
                if distance <= radius_km:
                    nearby.append({
                        "name": area.title(),
                        "distance_km": round(distance, 1),
                        "zone": coords["zone"]
                    })
        
        return sorted(nearby, key=lambda x: x["distance_km"])

    def get_recommendations_by_zone(self, zone):
        """Get area recommendations by zone type"""
        zone_areas = []
        
        for area, data in self.dubai_areas.items():
            if data["zone"] == zone:
                zone_areas.append(area.title())
        
        return zone_areas

    def validate_dubai_location(self, location_text):
        """Validate if a location is within Dubai"""
        if not location_text:
            return False
        
        location_lower = location_text.lower()
        
        # Check against known areas
        if self.normalize_location(location_text):
            return True
        
        # Check for Dubai keywords
        dubai_keywords = [
            "dubai", "uae", "emirates", "burj", "sheikh", "jumeirah", 
            "marina", "downtown", "deira", "creek", "mall", "souk"
        ]
        
        return any(keyword in location_lower for keyword in dubai_keywords)

    def get_location_context(self, location, query_type=None):
        """Get contextual information for location-based queries"""
        area_info = self.get_area_info(location)
        
        if not area_info:
            return f"Looking for recommendations in the {location} area of Dubai."
        
        context = f"Location: {area_info['name']} ({area_info['zone']} zone)"
        
        if area_info['nearby_areas']:
            nearby_names = [area['name'] for area in area_info['nearby_areas'][:3]]
            context += f". Nearby areas: {', '.join(nearby_names)}"
        
        return context

    def suggest_areas_by_interest(self, interest):
        """Suggest areas based on user interests"""
        interest_mapping = {
            "shopping": ["downtown dubai", "deira", "al barsha", "dubai marina"],
            "dining": ["downtown dubai", "dubai marina", "jbr", "jumeirah", "difc"],
            "nightlife": ["dubai marina", "jbr", "downtown dubai", "difc"],
            "culture": ["deira", "bur dubai", "al fahidi", "dubai creek"],
            "beach": ["jumeirah", "jbr", "palm jumeirah", "la mer"],
            "luxury": ["downtown dubai", "jumeirah", "difc", "palm jumeirah"],
            "budget": ["deira", "international city", "bur dubai"],
            "family": ["dubai marina", "jbr", "jumeirah", "arabian ranches"],
            "business": ["difc", "business bay", "downtown dubai", "dubai marina"]
        }
        
        interest_lower = interest.lower()
        for key, areas in interest_mapping.items():
            if key in interest_lower:
                return [area.title() for area in areas]
        
        return []
