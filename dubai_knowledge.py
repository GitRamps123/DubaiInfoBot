class DubaiKnowledge:
    def __init__(self):
        self.knowledge_base = {
            "dining": {
                "info": "Dubai offers world-class dining from street food to Michelin-starred restaurants",
                "popular_areas": ["Dubai Mall", "JBR", "Dubai Marina", "DIFC", "Jumeirah", "Downtown"],
                "cuisines": ["Arabic", "Indian", "Asian", "European", "American", "Persian", "Lebanese"],
                "price_ranges": "From AED 20 for street food to AED 500+ for fine dining"
            },
            "shopping": {
                "info": "Dubai is a shopping paradise with luxury malls, traditional souks, and outlets",
                "major_malls": ["Dubai Mall", "Mall of the Emirates", "Ibn Battuta Mall", "City Centre Meira"],
                "traditional_markets": ["Gold Souk", "Spice Souk", "Textile Souk", "Fish Market"],
                "outlets": ["Dubai Outlet Mall", "The Outlet Village"]
            },
            "transportation": {
                "metro": "Dubai Metro Red and Green lines cover major areas. Operating hours: 5 AM - midnight (weekdays)",
                "taxi": "RTA taxis available 24/7. Uber and Careem also operate",
                "buses": "Extensive RTA bus network covering all areas",
                "parking": "Paid parking in most areas. Free parking on Fridays and public holidays"
            },
            "healthcare": {
                "hospitals": ["Dubai Hospital", "Emirates Hospital", "Mediclinic", "NMC Healthcare"],
                "emergency": "Call 999 for emergency services",
                "insurance": "Health insurance mandatory for residents"
            },
            "attractions": {
                "iconic": ["Burj Khalifa", "Burj Al Arab", "Dubai Fountain", "Palm Jumeirah"],
                "cultural": ["Dubai Museum", "Al Fahidi Historical District", "Dubai Opera"],
                "adventure": ["Desert Safari", "Dubai Aquarium", "IMG Worlds of Adventure"],
                "beaches": ["JBR Beach", "Jumeirah Beach", "La Mer", "Kite Beach"]
            },
            "government_services": {
                "visa": "Tourist visas available on arrival for many nationalities",
                "emirates_id": "Required for all residents",
                "driving_license": "Can be obtained with valid residence visa",
                "business_setup": "Free zones available for 100% foreign ownership"
            },
            "areas": {
                "downtown": "Home to Burj Khalifa, Dubai Mall, and Dubai Fountain",
                "marina": "Modern waterfront living with beaches and dining",
                "jbr": "Beach destination with The Beach and The Walk",
                "deira": "Traditional Dubai with souks and heritage sites",
                "jumeirah": "Upscale residential area with beaches and hotels"
            },
            "safety": {
                "info": "Dubai is one of the safest cities in the world with very low crime rates",
                "women_safety": "Dubai is extremely safe for women, including solo female travelers",
                "general_safety": "Very safe for tourists and residents, with efficient police and security",
                "emergency_numbers": "Police: 999, Tourist Police: 800 4888",
                "cultural_respect": "Dress modestly in public areas, especially outside beach/pool areas",
                "areas_to_avoid": "Dubai has no dangerous areas, but avoid excessive drinking in public",
                "transportation_safety": "All public transport and taxis are safe, including for women traveling alone",
                "tips": [
                    "Dubai has 24/7 security and surveillance in most areas",
                    "Women can travel alone safely at any time of day",
                    "Respect local customs and dress codes",
                    "Keep emergency numbers handy",
                    "Use official taxis or ride-sharing apps"
                ]
            },
            "language": {
                "info": "English is widely spoken in Dubai and is the primary business language",
                "official_language": "Arabic is the official language, but English is extensively used",
                "tourist_friendly": "Dubai is very English-friendly for tourists and residents",
                "common_languages": ["English", "Arabic", "Hindi", "Urdu", "Tagalog", "French"],
                "business_language": "English is the main business and service language",
                "signage": "Most signs are in both Arabic and English",
                "services": "All tourist services, hotels, restaurants, and attractions operate in English",
                "tips": [
                    "English is sufficient for all tourist activities",
                    "Hotel staff and tour guides speak excellent English", 
                    "Restaurant menus are available in English",
                    "Transportation apps and services are in English",
                    "Learning basic Arabic phrases is appreciated but not necessary"
                ]
            },
            "nightlife": {
                "info": "Dubai offers vibrant nightlife with world-class clubs, bars, and entertainment venues",
                "popular_clubs": ["WHITE Dubai", "BASE Dubai", "Soho Garden", "Zero Gravity", "Cavalli Lounge"],
                "rooftop_bars": ["CÉ LA VIE", "40 Kong", "Aer", "Eve", "Mercury Lounge"],
                "beach_clubs": ["Zero Gravity", "Nikki Beach", "Azure Beach", "Barasti"],
                "areas": {
                    "downtown": ["40 Kong", "Armani Prive", "Atmosphere"],
                    "marina": ["Zero Gravity", "Barasti", "Marina Walk venues"],
                    "jbr": ["Zero Gravity", "Beach bars", "The Walk venues"],
                    "difc": ["CÉ LA VIE", "Zuma Bar", "Buddha Bar"]
                },
                "tips": [
                    "Dress code is smart casual to formal",
                    "Many venues require reservations, especially on weekends",
                    "Alcohol is served in licensed venues only",
                    "Most clubs open after 9 PM",
                    "Friday and Saturday are the busiest nights"
                ],
                "age_restrictions": "Must be 21+ for most venues"
            },
            "hotels": {
                "info": "Dubai offers luxury hotels from beachfront resorts to city center properties",
                "family_friendly": ["Atlantis The Palm", "JA Ocean View Hotel", "Jumeirah Beach Hotel", "Le Meridien Mina Seyahi", "Ritz-Carlton Dubai"],
                "luxury": ["Burj Al Arab", "Four Seasons Resort Dubai at Jumeirah Beach", "One&Only Royal Mirage", "Palazzo Versace Dubai"],
                "business": ["JW Marriott Marquis Dubai", "Conrad Dubai", "Fairmont Dubai", "Shangri-La Hotel Dubai"],
                "beach_hotels": ["Jumeirah Beach Hotel", "Le Meridien Mina Seyahi", "Sheraton Jumeirah Beach Resort", "Hilton Dubai Jumeirah Beach"],
                "areas": {
                    "jumeirah_beach": ["Jumeirah Beach Hotel", "Four Seasons Resort Dubai", "Le Meridien Mina Seyahi", "Sheraton Jumeirah Beach Resort", "Hilton Dubai Jumeirah Beach"],
                    "palm_jumeirah": ["Atlantis The Palm", "Waldorf Astoria Dubai Palm Jumeirah", "Fairmont The Palm"],
                    "downtown": ["Address Downtown", "Armani Hotel Dubai", "Rove Downtown"],
                    "marina": ["Address Dubai Marina", "Le Royal Meridien Beach Resort & Spa", "Ritz-Carlton Dubai International Financial Centre"]
                }
            }
        }

    def get_relevant_info(self, query, context=None):
        """Extract relevant information based on query and context"""
        query_lower = query.lower()
        relevant_sections = []
        
        # Map query keywords to knowledge sections
        keyword_mapping = {
            "food|dining|restaurant|eat": "dining",
            "shop|mall|buy|souk": "shopping", 
            "transport|metro|taxi|bus|drive": "transportation",
            "hospital|doctor|health|medical": "healthcare",
            "attraction|visit|tourist|sightseeing": "attractions",
            "visa|emirates id|license|government": "government_services",
            "area|neighborhood|location|where": "areas",
            "hotel|stay|accommodation|resort": "hotels",
            "safe|safety|security|women|crime|dangerous|solo|travel|tips|advice": "safety",
            "english|language|speak|understand|communicate|translation|barrier": "language",
            "club|clubs|bar|bars|nightlife|party|dance|music|entertainment|rooftop|lounge": "nightlife"
        }
        
        # Find matching sections
        import re
        for pattern, section in keyword_mapping.items():
            if re.search(pattern, query_lower):
                if section in self.knowledge_base:
                    relevant_sections.append(self.knowledge_base[section])
        
        # Add location-specific context
        location_context = ""
        if context and context.get('user_location'):
            location = context['user_location'].lower()
            location_context = f"Location Context: User is interested in {context['user_location']} area. "
            
            # Add specific area information
            for area_key, area_info in self.knowledge_base.get("areas", {}).items():
                if area_key in location:
                    location_context += f"{area_info} "
                    break
        
        # Format the knowledge for the AI
        knowledge_text = location_context
        if relevant_sections:
            knowledge_text += "Relevant Dubai Information:\n"
            for i, section in enumerate(relevant_sections, 1):
                if isinstance(section, dict):
                    knowledge_text += f"Section {i}:\n"
                    for key, value in section.items():
                        if isinstance(value, list):
                            knowledge_text += f"- {key}: {', '.join(value)}\n"
                        else:
                            knowledge_text += f"- {key}: {value}\n"
                    knowledge_text += "\n"
        
        return knowledge_text

    def get_area_recommendations(self, area_name):
        """Get specific recommendations for an area"""
        area_lower = area_name.lower()
        
        area_specific = {
            "downtown": {
                "dining": ["At.mosphere (Burj Khalifa)", "Zuma", "La Petite Maison"],
                "shopping": ["Dubai Mall", "Souk Al Bahar"],
                "attractions": ["Burj Khalifa", "Dubai Fountain", "Dubai Aquarium"]
            },
            "marina": {
                "dining": ["Pier 7", "Zero Gravity", "Barasti Beach Bar"],
                "shopping": ["Dubai Marina Mall", "Marina Walk"],
                "attractions": ["Dubai Marina Walk", "Marina Beach", "Skydiving Dubai"]
            },
            "jbr": {
                "dining": ["The Beach restaurants", "Ripe Market", "Beach bars"],
                "shopping": ["The Beach", "Marina Walk"],
                "attractions": ["JBR Beach", "Ain Dubai", "Water sports"]
            },
            "jumeirah": {
                "hotels": ["Jumeirah Beach Hotel", "Four Seasons Resort Dubai", "Le Meridien Mina Seyahi", "Sheraton Jumeirah Beach Resort", "Hilton Dubai Jumeirah Beach"],
                "family_hotels": ["Jumeirah Beach Hotel (excellent kids club)", "Le Meridien Mina Seyahi (family rooms)", "Sheraton Jumeirah Beach Resort (kids activities)"],
                "dining": ["Nathan Outlaw at Al Mahara", "La Parrilla", "Shimmers", "Azure Beach"],
                "attractions": ["Jumeirah Beach", "Wild Wadi Waterpark", "Souk Madinat Jumeirah", "Burj Al Arab viewpoint"],
                "beaches": ["Jumeirah Beach (public)", "Sunset Beach", "Kite Beach"]
            }
        }
        
        return area_specific.get(area_lower, {})

    def get_emergency_info(self):
        """Return emergency contact information"""
        return {
            "emergency": "999",
            "police": "999", 
            "fire": "997",
            "ambulance": "998",
            "tourist_helpline": "800 DUBAI (38224)",
            "dubai_municipality": "800 900"
        }
