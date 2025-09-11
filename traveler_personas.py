"""
Comprehensive traveler persona detection and recommendation system for Visit Dubai AI Agent
"""

class TravelerPersonas:
    def __init__(self):
        self.persona_keywords = {
            # PURPOSE OF TRAVEL
            'leisure': {
                'keywords': ['holiday', 'vacation', 'leisure', 'relaxing', 'fun', 'enjoy', 'sightseeing', 'tourist', 'tourism'],
                'recommendations': {
                    'attractions': ['Burj Khalifa', 'Dubai Mall', 'Desert Safari', 'Dubai Fountain', 'Jumeirah Beach'],
                    'dining': ['Casual dining', 'Cultural restaurants', 'Beach clubs', 'Rooftop venues'],
                    'activities': ['Shopping', 'Beach activities', 'Cultural tours', 'Entertainment shows'],
                    'areas': ['Downtown', 'JBR', 'Dubai Marina', 'Jumeirah']
                }
            },
            'business': {
                'keywords': ['business', 'meeting', 'conference', 'exhibition', 'MICE', 'corporate', 'work', 'client'],
                'recommendations': {
                    'areas': ['DIFC', 'Business Bay', 'Downtown', 'Dubai World Trade Centre'],
                    'dining': ['Business lunch venues', 'Fine dining', 'Hotel restaurants', 'Quick business meals'],
                    'transport': ['Metro to business districts', 'Taxi services', 'Car rental'],
                    'amenities': ['Business centers', 'Co-working spaces', 'Meeting rooms', 'WiFi hotspots']
                }
            },
            'bleisure': {
                'keywords': ['bleisure', 'business and leisure', 'extending business trip', 'work and play'],
                'recommendations': {
                    'areas': ['DIFC (business) + JBR (leisure)', 'Downtown (both)', 'Business Bay + Dubai Marina'],
                    'activities': ['After-work entertainment', 'Weekend leisure activities', 'Networking venues'],
                    'dining': ['Business lunch + evening leisure dining', 'Hotel restaurants', 'Rooftop bars']
                }
            },
            'vfr': {
                'keywords': ['visiting friends', 'visiting family', 'relatives', 'local friends', 'staying with'],
                'recommendations': {
                    'activities': ['Local experiences', 'Hidden gems', 'Affordable attractions', 'Cultural sites'],
                    'dining': ['Local favorites', 'Budget-friendly options', 'Street food', 'Traditional cuisine'],
                    'transport': ['Metro system', 'Local transportation tips', 'Ride-sharing']
                }
            },
            'religious': {
                'keywords': ['pilgrimage', 'religious', 'mosque', 'islamic', 'spiritual', 'hajj', 'umrah'],
                'recommendations': {
                    'sites': ['Jumeirah Mosque', 'Dubai Islamic Art Museum', 'Heritage Village'],
                    'dining': ['Halal restaurants', 'Traditional Arabic cuisine', 'Cultural dining'],
                    'culture': ['Islamic architecture', 'Cultural centers', 'Heritage tours'],
                    'respect': ['Prayer times', 'Dress codes', 'Cultural etiquette']
                }
            },
            'medical': {
                'keywords': ['medical', 'wellness', 'spa', 'health', 'treatment', 'doctor', 'hospital'],
                'recommendations': {
                    'facilities': ['Dubai Healthcare City', 'Top hospitals', 'Wellness centers', 'Spa resorts'],
                    'areas': ['Healthcare City', 'Jumeirah (spa resorts)', 'Downtown (medical centers)'],
                    'services': ['Medical tourism packages', 'Wellness retreats', 'Recovery facilities']
                }
            },
            'education': {
                'keywords': ['study', 'education', 'course', 'university', 'learning', 'academic'],
                'recommendations': {
                    'areas': ['Academic City', 'Knowledge Village', 'Downtown'],
                    'facilities': ['Libraries', 'Study spaces', 'Educational institutions'],
                    'activities': ['Cultural learning', 'Language exchange', 'Academic events']
                }
            },
            'sports': {
                'keywords': ['sports', 'marathon', 'tennis', 'golf', 'event', 'tournament', 'match'],
                'recommendations': {
                    'venues': ['Dubai Sports City', 'Meydan Racecourse', 'Golf courses', 'Tennis courts'],
                    'events': ['Dubai Marathon', 'Tennis championships', 'Horse racing', 'Formula 1'],
                    'activities': ['Water sports', 'Desert sports', 'Adventure activities']
                }
            },
            
            # TRAVEL STYLE & BUDGET
            'backpacker': {
                'keywords': ['backpacker', 'budget', 'cheap', 'hostels', 'low cost', 'affordable'],
                'recommendations': {
                    'accommodation': ['Hostels', 'Budget hotels', 'Shared accommodations'],
                    'dining': ['Street food', 'Food courts', 'Budget restaurants', 'Local eateries'],
                    'transport': ['Metro', 'Bus', 'Walking', 'Shared transport'],
                    'activities': ['Free attractions', 'Beach access', 'Public spaces', 'Walking tours']
                }
            },
            'flashpacker': {
                'keywords': ['flashpacker', 'comfortable budget', 'nice gear', 'quality budget'],
                'recommendations': {
                    'accommodation': ['Boutique hostels', 'Mid-range hotels', 'Aparthotels'],
                    'dining': ['Mid-range restaurants', 'Food halls', 'Trendy cafes'],
                    'transport': ['Metro + occasional taxi', 'Ride-sharing', 'Car rental'],
                    'activities': ['Paid attractions', 'Tours', 'Experiences']
                }
            },
            'luxury': {
                'keywords': ['luxury', 'high-end', 'premium', 'exclusive', 'VIP', 'first class', 'five star'],
                'recommendations': {
                    'accommodation': ['Burj Al Arab', 'Atlantis', 'Four Seasons', 'Luxury resorts'],
                    'dining': ['Michelin restaurants', 'Celebrity chef venues', 'Fine dining', 'Private dining'],
                    'transport': ['Luxury cars', 'Private drivers', 'Helicopter tours', 'Yacht charters'],
                    'activities': ['Private tours', 'VIP experiences', 'Exclusive venues', 'Luxury shopping']
                }
            },
            'digital_nomad': {
                'keywords': ['digital nomad', 'remote work', 'coworking', 'wifi', 'workation'],
                'recommendations': {
                    'areas': ['JLT', 'Business Bay', 'Dubai Marina', 'DIFC'],
                    'facilities': ['Co-working spaces', 'Cafes with WiFi', 'Business centers'],
                    'accommodation': ['Aparthotels', 'Serviced apartments', 'Long-stay hotels'],
                    'amenities': ['High-speed internet', 'Meeting rooms', 'Networking events']
                }
            },
            'adventure': {
                'keywords': ['adventure', 'extreme', 'adrenaline', 'outdoor', 'thrill', 'exciting'],
                'recommendations': {
                    'activities': ['Desert safari', 'Skydiving', 'Dune bashing', 'Water sports', 'Rock climbing'],
                    'venues': ['Desert', 'Palm Jumeirah', 'Jebel Jais', 'Adventure parks'],
                    'experiences': ['Bungee jumping', 'Zip lining', 'Off-road tours', 'Extreme sports']
                }
            },
            'foodie': {
                'keywords': ['foodie', 'cuisine', 'culinary', 'restaurants', 'food tour', 'gastronomy'],
                'recommendations': {
                    'experiences': ['Food tours', 'Cooking classes', 'Market visits', 'Chef experiences'],
                    'areas': ['DIFC', 'JBR', 'Dubai Mall', 'Souk areas'],
                    'cuisine': ['Emirati', 'Arabic', 'International', 'Street food', 'Fine dining'],
                    'venues': ['Local markets', 'Food festivals', 'Celebrity chef restaurants']
                }
            },
            'shopping': {
                'keywords': ['shopping', 'mall', 'brands', 'retail', 'souvenirs', 'gold', 'fashion'],
                'recommendations': {
                    'malls': ['Dubai Mall', 'Mall of the Emirates', 'Ibn Battuta', 'City Walk'],
                    'markets': ['Gold Souk', 'Spice Souk', 'Textile Souk', 'Friday Market'],
                    'areas': ['Downtown', 'JBR', 'Deira', 'Karama'],
                    'experiences': ['Shopping tours', 'Personal shopping', 'Tax-free shopping']
                }
            },
            
            # PARTY COMPOSITION
            'solo': {
                'keywords': ['solo', 'alone', 'single', 'myself', 'individual'],
                'recommendations': {
                    'safety': ['Safe areas', 'Well-lit places', 'Tourist police contacts'],
                    'activities': ['Solo-friendly tours', 'Museum visits', 'Beach walks', 'Cafe culture'],
                    'social': ['Group tours', 'Meetup events', 'Social venues', 'Networking spaces']
                }
            },
            'couple': {
                'keywords': ['couple', 'romantic', 'honeymoon', 'anniversary', 'partner', 'two of us'],
                'recommendations': {
                    'activities': ['Romantic dinners', 'Sunset tours', 'Couple spa', 'Private experiences'],
                    'venues': ['Rooftop restaurants', 'Beach resorts', 'Luxury hotels', 'Scenic spots'],
                    'experiences': ['Dhow cruise', 'Desert romance', 'Private dining', 'Couple activities']
                }
            },
            'family': {
                'keywords': ['family', 'kids', 'children', 'toddler', 'baby', 'stroller', 'child-friendly'],
                'recommendations': {
                    'activities': ['Theme parks', 'Aquariums', 'Beach activities', 'Family entertainment'],
                    'facilities': ['Stroller access', 'Baby changing', 'Kid menus', 'Family rooms'],
                    'venues': ['Dubai Mall Aquarium', 'Wild Wadi', 'KidZania', 'Legoland'],
                    'services': ['Babysitting', 'Kids clubs', 'Family transport']
                }
            },
            'seniors': {
                'keywords': ['seniors', 'elderly', 'older', 'retirement', 'accessibility', 'comfort'],
                'recommendations': {
                    'accessibility': ['Wheelchair access', 'Elevator access', 'Comfortable seating'],
                    'activities': ['Cultural tours', 'Gentle walks', 'Museums', 'Heritage sites'],
                    'services': ['Mobility assistance', 'Medical facilities nearby', 'Comfort amenities'],
                    'transport': ['Easy transport options', 'Short distances', 'Comfortable vehicles']
                }
            },
            
            # ACCESSIBILITY & NEEDS
            'wheelchair': {
                'keywords': ['wheelchair', 'mobility', 'disabled', 'accessibility', 'accessible'],
                'recommendations': {
                    'venues': ['Accessible attractions', 'Wheelchair-friendly malls', 'Accessible hotels'],
                    'transport': ['Accessible metro', 'Special transport', 'Wheelchair taxis'],
                    'facilities': ['Accessible bathrooms', 'Ramps', 'Elevators', 'Special parking']
                }
            },
            'dietary': {
                'keywords': ['halal', 'vegetarian', 'vegan', 'gluten-free', 'lactose-free', 'kosher', 'dietary'],
                'recommendations': {
                    'dining': ['Halal restaurants', 'Vegetarian options', 'Vegan venues', 'Special dietary menus'],
                    'markets': ['Organic markets', 'Specialty stores', 'Health food stores'],
                    'guidance': ['Dietary certifications', 'Safe dining options', 'Food labels']
                }
            },
            
            # TRIP PATTERN
            'first_timer': {
                'keywords': ['first time', 'never been', 'new to dubai', 'first visit'],
                'recommendations': {
                    'essentials': ['Must-see attractions', 'Basic orientation', 'Cultural basics', 'Essential experiences'],
                    'guidance': ['City overview', 'Transportation basics', 'Cultural tips', 'Safety information'],
                    'priorities': ['Top 10 attractions', 'Essential experiences', 'Photo spots', 'Cultural sites']
                }
            },
            'repeat': {
                'keywords': ['again', 'back', 'return', 'repeat', 'previously visited', 'been before'],
                'recommendations': {
                    'new': ['New attractions', 'Recent openings', 'Hidden gems', 'Seasonal experiences'],
                    'different': ['Alternative areas', 'New perspectives', 'Updated venues', 'Expanded experiences']
                }
            },
            'stopover': {
                'keywords': ['stopover', 'layover', 'transit', 'connecting flight', 'few hours'],
                'recommendations': {
                    'quick': ['Airport vicinity', 'Quick tours', 'Nearby attractions', 'Time-efficient activities'],
                    'logistics': ['Luggage storage', 'Transportation time', 'Return timing', 'Visa requirements']
                }
            }
        }
    
    def detect_personas(self, query, context=None):
        """Detect traveler personas from query and context (optimized for speed)"""
        detected_personas = []
        query_lower = query.lower()
        
        # Quick keyword matching - only check most relevant personas
        for persona, data in self.persona_keywords.items():
            if any(keyword in query_lower for keyword in data['keywords'][:5]):  # Check only first 5 keywords for speed
                detected_personas.append(persona)
                if len(detected_personas) >= 3:  # Limit to 3 personas for performance
                    break
        
        # Skip context checking for simple queries to improve speed
        if len(query_lower.split()) <= 3:  # Only check context for longer queries
            return detected_personas
        
        # Quick context check for additional clues
        if context and context.get('chat_history'):
            for msg in context['chat_history'][-2:]:  # Check only last 2 messages
                msg_content = msg.get('content', '').lower()
                for persona in ['luxury', 'budget', 'family', 'business']:  # Check only key personas
                    if persona in self.persona_keywords and any(keyword in msg_content for keyword in self.persona_keywords[persona]['keywords'][:3]):
                        if persona not in detected_personas:
                            detected_personas.append(persona)
                            break
        
        return detected_personas[:3]  # Return max 3 personas
    
    def get_persona_recommendations(self, personas):
        """Get recommendations based on detected personas"""
        recommendations = {}
        
        for persona in personas:
            if persona in self.persona_keywords:
                persona_recs = self.persona_keywords[persona].get('recommendations', {})
                for category, items in persona_recs.items():
                    if category not in recommendations:
                        recommendations[category] = []
                    recommendations[category].extend(items)
        
        # Remove duplicates while preserving order
        for category in recommendations:
            seen = set()
            recommendations[category] = [x for x in recommendations[category] 
                                       if not (x in seen or seen.add(x))]
        
        return recommendations
    
    def format_persona_guidance(self, personas, recommendations):
        """Format persona-specific guidance for the AI response"""
        if not personas:
            return ""
        
        guidance = f"\n\nPERSONA-SPECIFIC GUIDANCE (Detected: {', '.join(personas)}):\n"
        
        # Add specific instructions based on personas
        if 'luxury' in personas:
            guidance += "- Focus on premium experiences, high-end venues, and exclusive services\n"
        if 'budget' in personas or 'backpacker' in personas:
            guidance += "- Emphasize affordable options, free activities, and money-saving tips\n"
        if 'family' in personas:
            guidance += "- Prioritize family-friendly venues, safety, and kid-appropriate activities\n"
        if 'business' in personas:
            guidance += "- Include business districts, professional services, and efficient transportation\n"
        if 'foodie' in personas:
            guidance += "- Highlight culinary experiences, local cuisine, and dining recommendations\n"
        if 'first_timer' in personas:
            guidance += "- Provide essential information, must-see attractions, and basic orientation\n"
        if 'accessibility' in personas or 'wheelchair' in personas:
            guidance += "- Ensure all recommendations include accessibility information\n"
        
        return guidance