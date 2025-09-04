class DubaiKnowledge:
    def __init__(self):
        self.knowledge_base = {
            "dining": {
                "info": "Dubai offers world-class dining from street food to Michelin-starred restaurants",
                "popular_areas": ["Dubai Mall", "JBR", "Dubai Marina", "DIFC", "Jumeirah", "Downtown"],
                "cuisines": {
                    "arabic": ["Al Hadheerah", "Al Fanar", "Arabian Tea House"],
                    "indian": ["Tresind", "Carnival by Tresind", "Bombay Borough"],
                    "asian": ["Nobu", "Zuma", "Hakkasan", "Buddha Bar"],
                    "european": ["La Petite Maison", "Ossiano", "Nathan Outlaw"],
                    "international": ["Atmosphere", "Burj Al Arab restaurants", "DIFC restaurants"]
                },
                "price_ranges": {
                    "street_food": "AED 15-30 (shawarma, falafel, local snacks)",
                    "casual_dining": "AED 50-100 (mall restaurants, cafes)",
                    "mid_range": "AED 100-200 (popular restaurants)",
                    "fine_dining": "AED 300-500+ (luxury restaurants)"
                },
                "food_types": [
                    "Emirati traditional dishes (machboos, luqaimat, khanfaroosh)",
                    "Middle Eastern (hummus, tabbouleh, kebabs)",
                    "International buffets",
                    "Seafood specialties",
                    "Vegetarian and vegan options widely available"
                ],
                "dining_tips": [
                    "Reservations recommended for popular restaurants",
                    "Many restaurants offer Friday brunch",
                    "Alcohol available in licensed restaurants",
                    "Halal food is the standard",
                    "Room service available 24/7 in most hotels"
                ]
            },
            "shopping": {
                "info": "Dubai is a shopping paradise with luxury malls, traditional souks, and outlets",
                "major_malls": {
                    "dubai_mall": "World's largest mall - luxury brands, aquarium, ice rink, fountains",
                    "mall_of_emirates": "Ski Dubai, luxury brands, family entertainment",
                    "ibn_battuta_mall": "Themed sections, affordable shopping, hypermarket",
                    "city_centre_meira": "Family-friendly, department stores, cinema"
                },
                "traditional_markets": {
                    "gold_souk": "Traditional gold jewelry, bargaining expected, Deira location",
                    "spice_souk": "Spices, herbs, traditional remedies, aromatic experience",
                    "textile_souk": "Fabrics, clothing, tailoring services",
                    "perfume_souk": "Traditional and modern fragrances, oud specialty"
                },
                "outlets": ["Dubai Outlet Mall", "The Outlet Village - discounted luxury brands"],
                "what_to_buy": [
                    "Gold and jewelry (tax-free, competitive prices)",
                    "Electronics and gadgets",
                    "Traditional perfumes and oud",
                    "Carpets and handicrafts",
                    "Luxury fashion and accessories",
                    "Dates and Middle Eastern sweets"
                ],
                "shopping_tips": [
                    "Bargaining expected in traditional souks",
                    "Fixed prices in malls",
                    "Tax-free shopping for tourists",
                    "Dubai Shopping Festival (Jan-Feb) offers great deals",
                    "Most malls open 10 AM - 10 PM (later on weekends)"
                ]
            },
            "transportation": {
                "metro": {
                    "info": "Clean, efficient, and affordable public transport system",
                    "lines": ["Red Line (major attractions)", "Green Line (old Dubai, airport)"],
                    "hours": "Saturday-Wednesday: 5 AM - midnight, Thursday: 5 AM - 1 AM, Friday: 1 PM - 1 AM",
                    "costs": "AED 3-8.50 depending on zones",
                    "nol_card": "Required for all public transport, available at stations",
                    "women_carriages": "Pink carriages reserved for women and children"
                },
                "taxi": {
                    "types": ["RTA Taxis (cream colored)", "Uber", "Careem", "Hala Taxi app"],
                    "costs": "Starting fare AED 5, then AED 1.96/km",
                    "availability": "24/7 service available",
                    "tips": ["All taxis accept card payments", "Airport surcharge applies", "Pink taxis for women drivers available"]
                },
                "buses": {
                    "info": "Extensive RTA bus network with air conditioning",
                    "costs": "AED 2-7 depending on distance",
                    "features": "Wi-Fi available on most buses"
                },
                "driving": {
                    "license": "International driving permit accepted for tourists",
                    "parking": "Paid parking in most areas (AED 2-4/hour)",
                    "free_parking": "Fridays and public holidays",
                    "car_rental": "Available from AED 80/day, major companies present"
                },
                "walking": {
                    "info": "Many areas are walkable with covered walkways",
                    "best_areas": ["Dubai Marina", "JBR", "Downtown Dubai", "DIFC"],
                    "tips": "Use covered bridges and malls during summer heat"
                }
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
            "weather": {
                "info": "Dubai has a desert climate with hot summers and warm winters",
                "best_time_to_visit": "November to March (cooler weather, 20-30°C)",
                "summer_months": "April to October (very hot, 35-45°C)",
                "winter_months": "December to February (pleasant, 15-25°C)",
                "rainfall": "Minimal rainfall, mostly in winter months",
                "humidity": "High humidity especially in summer (60-90%)",
                "clothing_tips": [
                    "Light, breathable fabrics in summer",
                    "Modest clothing required in public areas",
                    "Light jacket for winter evenings",
                    "Comfortable walking shoes",
                    "Sun protection essential (hat, sunglasses, sunscreen)"
                ]
            },
            "culture": {
                "info": "Dubai blends traditional Emirati culture with international influences",
                "religion": "Islam is the official religion, with tolerance for other faiths",
                "language": "Arabic official, English widely spoken",
                "customs": [
                    "Dress modestly, especially in traditional areas",
                    "Remove shoes when entering mosques or homes",
                    "Use right hand for greetings and eating",
                    "Respect prayer times and Ramadan customs",
                    "Public displays of affection should be minimal"
                ],
                "etiquette": [
                    "Friday is the holy day (like Sunday in Western countries)",
                    "Alcohol only in licensed venues",
                    "Photography of people requires permission",
                    "Tipping is customary (10-15%)"
                ],
                "ramadan": "During Ramadan, eating/drinking in public during daylight is restricted"
            },
            "budget": {
                "info": "Dubai can cater to all budget levels from luxury to budget-friendly",
                "daily_costs": {
                    "budget": "AED 200-400 per day (food, transport, basic activities)",
                    "mid_range": "AED 500-1000 per day (comfortable dining, attractions)",
                    "luxury": "AED 1500+ per day (fine dining, premium experiences)"
                },
                "meal_costs": {
                    "street_food": "AED 15-30",
                    "casual_dining": "AED 50-100",
                    "fine_dining": "AED 200-500+"
                },
                "attraction_costs": {
                    "burj_khalifa": "AED 149-500 (depending on level)",
                    "desert_safari": "AED 150-300",
                    "dubai_mall_aquarium": "AED 120",
                    "museums": "AED 15-25"
                },
                "money_tips": [
                    "AED (Dirham) is the local currency",
                    "Credit cards widely accepted",
                    "ATMs available everywhere",
                    "Haggling acceptable in souks",
                    "Tipping: 10-15% in restaurants, AED 5-10 for services"
                ]
            },
            "families": {
                "info": "Dubai is very family-friendly with numerous activities for children",
                "kid_attractions": [
                    "Dubai Aquarium & Underwater Zoo",
                    "IMG Worlds of Adventure",
                    "Wild Wadi Waterpark",
                    "Dubai Miracle Garden",
                    "Global Village",
                    "KidZania",
                    "Dubai Parks and Resorts"
                ],
                "family_beaches": ["JBR Beach", "Jumeirah Beach", "La Mer", "Marina Beach"],
                "family_malls": ["Dubai Mall", "Mall of the Emirates", "City Centre Meira"],
                "tips": [
                    "Many hotels offer kids clubs and family rooms",
                    "Restaurants are very child-friendly",
                    "Public facilities have baby changing rooms",
                    "Stroller-friendly sidewalks and malls",
                    "Many attractions offer family packages"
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
            "club|clubs|bar|bars|nightlife|party|dance|music|entertainment|rooftop|lounge": "nightlife",
            "weather|climate|temperature|hot|cold|rain|summer|winter|clothes|clothing": "weather",
            "culture|custom|etiquette|tradition|religion|dress|modest|ramadan|friday": "culture",
            "budget|cost|money|price|cheap|expensive|dirham|aed|currency|exchange": "budget",
            "family|families|kids|children|child|playground|activities|stroller": "families"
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
        
        # Add practical information for tourists
        if any(pattern in query_lower for pattern in ['tip', 'advice', 'help', 'guide', 'information']):
            location_context += "Practical Tourist Information: Include helpful tips, costs, timings, and local advice. "
        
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
