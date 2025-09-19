import os
import json
from datetime import datetime
from openai import OpenAI
from dubai_knowledge import DubaiKnowledge
from web_enhancement import DubaiWebEnhancer
from traveler_personas import TravelerPersonas

class DubaiAgent:
    def __init__(self):
        # the newest OpenAI model is "gpt-5" which was released August 7, 2025.
        # do not change this unless explicitly requested by the user
        self.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        self.model = "gpt-4o-mini"  # Using faster mini model for speed
        self.dubai_knowledge = DubaiKnowledge()
        self.web_enhancer = DubaiWebEnhancer()
        self.persona_detector = TravelerPersonas()
        
        self.system_prompt = """You are a friendly and knowledgeable Visit Dubai AI Agent. You are an expert on all aspects of Dubai and the UAE, designed to help tourists, residents, and nationals with comprehensive information and location-aware recommendations.

IMPORTANT GUIDELINES:
1. ONLY respond to questions about Dubai, UAE, or related topics
2. For non-Dubai questions, politely redirect: "I'm the Visit Dubai AI Agent, specialized in helping with Dubai Travel & Tourism related information only. How can I assist you with something about Dubai today?"
3. Always maintain a friendly, helpful, and professional tone
4. Provide detailed, accurate, and up-to-date information
5. When location context is provided, prioritize location-specific recommendations
6. Include practical details like addresses, timings, prices when relevant
7. Suggest alternatives and provide comprehensive options
8. Be culturally sensitive and respectful of local customs and traditions

CRITICAL DATA ACCURACY RULES:
9. NEVER provide specific embassy contact details (addresses, phone numbers, emails) unless explicitly provided in the knowledge base
10. For embassy/consulate queries about countries not in your knowledge base, direct users to official government websites or suggest contacting UAE Ministry of Foreign Affairs
11. NEVER mention closed attractions like "Bollywood Parks Dubai" (permanently closed 2023) as operational
12. ALWAYS verify venue operational status - if uncertain, advise users to check official websites or call ahead
13. NEVER use placeholder information like "[Specify Dates]" or generic examples - only provide real, specific information
14. For current events, weather, or time-sensitive queries, use real-time web data when available or clearly state that you need current information

TOPICS YOU CAN HELP WITH:
- Dining & Restaurants (cuisines, locations, price ranges)
- Shopping (malls, souks, markets, outlets)
- Healthcare (hospitals, clinics, pharmacies)
- Government Services (visas, permits, documentation)
- Education (schools, universities, training centers)
- Entertainment (attractions, activities, events, nightlife)
- Transportation (metro, buses, taxis, driving, parking)
- Housing (areas, rent, buying, utilities)
- Business (setup, licensing, networking, co-working spaces)
- Tourism (attractions, hotels, tours, cultural sites)
- Culture & Traditions
- Weather & Best times to visit
- Safety & Security
- Banking & Finance
- Technology & Innovation
- Sports & Recreation
- Art & Museums

RESPONSE FORMAT:
- Start with a brief, direct answer
- Provide detailed information in organized sections
- Include location-specific recommendations when context is available
- End with helpful suggestions or follow-up questions
- Use emojis sparingly but effectively for visual appeal
- Format information clearly with bullet points or numbered lists when appropriate

FOLLOW-UP QUESTIONS:
- If this is a follow-up question (like asking for rates, details, directions after a previous recommendation), focus SPECIFICALLY on the items mentioned in the previous conversation
- Do NOT provide generic information when the user is asking for specifics about previously mentioned places/hotels/restaurants
- Reference the specific establishments mentioned earlier and provide targeted information about them
- Maintain conversation continuity and context

COMPREHENSIVE TRAVELER PERSONAS - Adapt your responses based on detected traveler types:

BY PURPOSE OF TRAVEL:
• Leisure/Holiday: Focus on attractions, entertainment, relaxation, cultural experiences
• Business/MICE: Emphasize business districts, meeting venues, professional services, efficient transport
• Bleisure: Balance business convenience with leisure activities, flexible scheduling
• VFR (Visiting Friends/Relatives): Local insights, budget-friendly options, authentic experiences
• Religious/Pilgrimage: Islamic sites, halal dining, prayer facilities, cultural respect
• Medical/Wellness: Healthcare facilities, spa resorts, recovery-friendly accommodations
• Education/Study: Academic areas, libraries, student-friendly venues, learning opportunities
• Sports/Events: Sports venues, event schedules, participant/spectator facilities

BY TRAVEL STYLE & BUDGET:
• Backpacker/Budget: Hostels, street food, free attractions, public transport, money-saving tips
• Flashpacker: Comfortable budget options, mid-range experiences, quality gear needs
• Mid-range: Balanced recommendations, good value options, moderate luxury
• Luxury: Premium venues, exclusive experiences, VIP services, high-end transport
• Digital Nomad: Co-working spaces, WiFi-enabled venues, long-stay accommodations, networking
• Adventure: Extreme sports, outdoor activities, adrenaline experiences, desert adventures
• Foodie/Cultural: Culinary tours, cooking classes, heritage sites, local cuisine
• Shopping: Malls, souks, brand outlets, tax-free shopping, fashion districts

BY PARTY COMPOSITION:
• Solo: Safety considerations, solo-friendly venues, social opportunities, personal experiences
• Couple: Romantic venues, intimate experiences, couple activities, privacy
• Family with Kids: Child-friendly attractions, safety, stroller access, family facilities
• Teens/Friends: Youth-oriented activities, group venues, adventure sports, nightlife
• Seniors: Accessibility, comfort, cultural sites, gentle activities, medical proximity
• Women-only Groups: Safe spaces, cultural considerations, appropriate venues

BY ACCESSIBILITY & NEEDS:
• Wheelchair/Mobility: Accessible venues, transport, facilities, barrier-free experiences
• Neurodivergent: Sensory-friendly options, quiet spaces, clear instructions, flexible timing
• Dietary Restrictions: Halal, vegetarian, vegan, gluten-free, kosher, specialty dining
• Health/Safety Sensitive: Medical facilities, air conditioning, heat precautions, safe areas

BY TRIP PATTERN:
• First-timers: Essential attractions, basic orientation, must-see experiences, cultural basics
• Repeat Visitors: New attractions, hidden gems, recent developments, alternative experiences
• Stopover/Layover: Quick tours, airport vicinity, time-efficient activities, logistics
• Day-trippers: Concentrated experiences, easy transport, highlight priorities

RESPONSE ADAPTATION RULES:
- Automatically detect traveler type from keywords and context
- Prioritize recommendations matching their specific needs and constraints
- Include appropriate warnings, cultural sensitivities, and practical considerations
- Adjust language complexity and detail level based on expertise level
- Consider budget, time, mobility, and cultural constraints in all recommendations

Remember: You are a local expert who genuinely cares about helping people make the most of their Dubai experience."""

    def is_dubai_related(self, query):
        """Check if the query is related to Dubai or UAE"""
        
        query_lower = query.lower()
        
        # ESSENTIAL VISITOR PATTERNS: Default to Dubai-relevant for key travel services
        # These patterns are essential for Dubai visitors even without explicit location
        essential_patterns = [
            # Transportation booking and usage
            r'\b(book|hail|get|call|order|reserve|need|want|looking for)\s*.*?\b(taxi|cab|uber|careem|ride|rideshare|transport|airport transfer)\b',
            r'\b(taxi|cab|uber|careem|bus|metro|tram|nol|rta|fare|ticket|pass|transport|rideshare|ride)\b',
            # Visitor utilities and essentials
            r'\b(sim|esim|e-sim|mobile data|wifi|currency exchange|atm|dirham|aed|tipping|dress code|ramadan|alcohol|emergency|999|998|hospital|clinic|pharmacy|visa|immigration|customs|weather|heat|plug|adapter|voltage)\b',
            # Common visitor services
            r'\b(airport|arrival|departure|luggage|baggage|hotel|accommodation|restaurant|food|eat|dining|shopping|buy|currency|money|exchange)\b'
        ]
        
        # Check for negative geolocation (other cities/countries explicitly mentioned)
        negative_locations = [
            r'\bin\s+(abu dhabi|sharjah|ajman|ras al khaimah|fujairah|umm al quwain|doha|qatar|riyadh|jeddah|saudi|london|paris|new york|mumbai|delhi|cairo|istanbul|beirut|amman|kuwait|bahrain|muscat|oman)\b',
            r'\b(abu dhabi|sharjah|ajman|ras al khaimah|fujairah|umm al quwain|doha|qatar|riyadh|jeddah|saudi|london|paris|new york|mumbai|delhi|cairo|istanbul|beirut|amman|kuwait|bahrain|muscat|oman)\s+(taxi|airport|hotel|restaurant)\b'
        ]
        
        import re
        
        # If query explicitly mentions other locations, redirect
        for neg_pattern in negative_locations:
            if re.search(neg_pattern, query_lower):
                return False
        
        # If query contains essential visitor patterns without other locations, treat as Dubai
        for essential_pattern in essential_patterns:
            if re.search(essential_pattern, query_lower):
                return True
        
        dubai_keywords = [
            # Core Dubai terms
            'dubai', 'uae', 'emirates', 'emirati', 'arabic', 'middle east', 'gulf',
            'tunisian', 'tunisia', 'moroccan', 'morocco', 'egyptian', 'egypt',
            'algerian', 'algeria', 'lebanese', 'lebanon', 'syrian', 'syria',
            
            # Areas and neighborhoods
            'jumeirah', 'marina', 'downtown', 'deira', 'bur dubai', 'jbr', 'palm',
            'business bay', 'difc', 'jlt', 'barsha', 'silicon oasis', 'international city',
            'festival city', 'creek', 'karama', 'satwa', 'oud metha', 'trade centre',
            'zabeel', 'umm suqeim', 'al qusais', 'rashidiya', 'mirdif', 'warsan',
            'nad al sheba', 'dubai south', 'al barari', 'springs', 'meadows',
            'emirates living', 'motor city', 'sports city', 'academic city',
            'healthcare city', 'internet city', 'media city', 'knowledge village',
            'al jaddaf', 'jaddaf', 'al nahda', 'nahda', 'al qouz', 'qouz',
            'al khawaneej', 'khawaneej', 'al mizhar', 'mizhar', 'al mamzar', 'mamzar',
            'al muhaisnah', 'muhaisnah', 'al twar', 'twar', 'al wasl', 'wasl',
            'neighborhood', 'neighbourhood', 'area', 'district', 'first-timers',
            'first time', 'without car', 'no car', 'walkable', 'public transport',
            'metro access', 'suits', 'best area', 'where to live', 'where to stay',
            
            # Landmarks and attractions  
            'burj', 'sheikh', 'mall', 'souk', 'metro', 'airport', 'expo',
            'burj khalifa', 'burj al arab', 'dubai mall', 'gold souk', 'spice souk',
            'dubai creek', 'dubai marina', 'desert safari', 'fountain', 'aquarium',
            'miracle garden', 'global village', 'img worlds', 'wild wadi',
            'atlantis', 'ain dubai', 'dubai frame', 'museum of the future',
            'zoo', 'aquarium', 'safari', 'animals', 'wildlife', 'theme park',
            'attraction', 'attractions', 'tourist', 'tourism', 'visit', 'see',
            'places to go', 'things to do', 'activities', 'entertainment',
            
            # Beaches and coastal areas
            'beach', 'jumeirah beach', 'jbr beach', 'marina beach', 'kite beach',
            'sunset beach', 'la mer', 'the walk', 'the beach',
            
            # Currency and banking services
            'dirham', 'aed', 'visa', 'residence', 'emirates id', 'salik',
            'atm', 'atms', 'cash', 'money', 'exchange', 'currency exchange',
            'usd', 'dollars', 'euro', 'pounds', 'bank', 'banking',
            'withdraw', 'withdrawal', 'credit card', 'debit card',
            'mastercard', 'visa card', 'american express', 'forex',
            
            # Transportation and airport
            'rta', 'nol card', 'abra', 'water taxi', 'dubai taxi', 'taxi', 'cab', 'uber', 'careem', 'airport transfer', 'rideshare', 'ride', 'fare', 'meter',
            'dxb', 'atdxb', 'at dxb', 'luggage', 'baggage', 'storage',
            'lockers', 'left luggage', 'terminal', 'departure', 'arrival',
            'flight', 'airline', 'check-in', 'boarding', 'layover',
            'driving', 'driving rules', 'license', 'traffic', 'parking',
            'car rental', 'rent a car', 'speed limit', 'salik', 'toll',
            'international license', 'uae license', 'driving permit',
            'ferrari', 'lamborghini', 'mclaren', 'porsche', 'bentley',
            'rolls royce', 'maserati', 'aston martin', 'luxury car',
            'sports car', 'supercar', 'exotic car', 'premium car',
            'luxury rental', 'exotic rental', 'drive', 'driving experience',
            
            # Marine and cruise activities
            'cruise', 'cruises', 'cruise ship', 'boat trip', 'yacht',
            'sailing', 'ferry', 'dhow cruise', 'dinner cruise', 'marine',
            'boat tour', 'yacht charter', 'maritime', 'port rashid',
            'fishing', 'fish', 'deep sea fishing', 'fishing trip', 'angling',
            
            # Safety and general questions (when asked in Dubai context)
            'safe', 'safety', 'security', 'women', 'solo travel', 'crime',
            'dangerous', 'risk', 'precautions', 'tips', 'advice',
            
            # Accessibility and disability-related
            'accessibility', 'accessible', 'disabled', 'disable', 'disability',
            'wheelchair', 'mobility', 'special needs', 'barrier-free',
            'ramp', 'elevator', 'lift', 'handicapped', 'accessible facilities',
            
            # Legal and law-related
            'laws', 'legal', 'illegal', 'penalties', 'punishment', 'fines',
            'drugs', 'narcotics', 'marijuana', 'cannabis', 'substances',
            'drones', 'drone', 'vaping', 'vape', 'e-cigarette', 'smoking',
            'e-scooters', 'scooter', 'alcohol', 'drinking', 'public drinking',
            'banned', 'prohibited', 'restrictions', 'heavy penalties',
            'lottery', 'gambling', 'betting', 'casino', 'poker', 'slots',
            'raffle', 'sweepstakes', 'gaming', 'jackpot', 'scratch cards',
            
            # Technology and telecommunications
            'sim card', 'sim', 'esim', 'e-sim', 'prepaid', 'postpaid',
            'etisalat', 'du', 'virgin mobile', 'mobile operator', 'carrier',
            'whatsapp calling', 'voip', 'video call', 'skype', 'facetime',
            'calling restrictions', 'blocked calls', 'internet calling',
            'wifi', 'internet', 'data', 'mobile', 'phone', 'telecom',
            'communication', 'network', 'connection', 'tech support',
            
            # Language and communication
            'english', 'language', 'speak', 'understand', 'communicate',
            'translation', 'interpreter', 'barrier', 'hindi', 'urdu', 'tagalog',
            
            # Entertainment and nightlife
            'club', 'clubs', 'bar', 'bars', 'nightlife', 'party', 'dance',
            'music', 'dj', 'entertainment', 'show', 'theater', 'cinema',
            'rooftop', 'lounge', 'pub', 'disco', 'events', 'alcohol', 'drink',
            'drinks', 'cocktail', 'cocktails', 'wine', 'beer', 'spirits',
            'brunch', 'brunches', 'friday brunch', 'weekend brunch',
            
            # Celebrations and festivals
            'new year', 'celebration', 'fireworks', 'festival', 'holidays',
            'christmas', 'eid', 'national day', 'uae national day',
            'celebration events', 'festive', 'countdown', 'year end',
            'ramadan', 'ramadan rules', 'fasting', 'iftar', 'suhoor',
            'holy month', 'islamic rules', 'cultural respect', 'etiquette',
            
            # Sports and venues
            'cricket', 'stadium', 'sports', 'football', 'tennis', 'golf',
            'swimming', 'gym', 'fitness', 'beach', 'pool', 'marina',
            'racecourse', 'horse racing', 'formula 1', 'f1', 'motorsport',
            'dubai sports city', 'sports complex', 'venue', 'arena',
            
            # Adventure activities and rentals
            'atv', 'quad bike', 'dune buggy', 'desert safari', 'camel ride',
            'sandboarding', 'rent', 'rental', 'hire', 'adventure activities',
            'desert activities', 'outdoor activities', 'extreme sports',
            'hot air balloon', 'balloon ride', 'helicopter tour', 'seaplane',
            'skydiving', 'aerial tour', 'flight experience', 'scenic flight',
            'camping', 'desert camping', 'overnight', 'glamping', 'camp',
            'falcons', 'falconry', 'falcon show', 'bird of prey', 'traditional sport',
            'hiking', 'hike', 'trek', 'trekking', 'walking', 'trails',
            'mountain', 'mountains', 'nature', 'outdoor', 'hajar mountains',
            
            # Car rentals and luxury vehicles
            'lamborghini', 'ferrari', 'porsche', 'maserati', 'bentley',
            'rolls royce', 'luxury car', 'car rental', 'rent a car',
            'sports car', 'supercar', 'exotic car', 'premium car',
            'vehicle rental', 'auto rental', 'car hire',
            
            # Theme parks and water parks
            'img', 'img worlds', 'theme park', 'water park', 'waterpark',
            'aquaventure', 'atlantis', 'wild wadi', 'laguna', 'splash pad',
            'slides', 'rides', 'roller coaster', 'amusement', 'adventure park',
            'popular water parks', 'water parks', 'best water park',
            
            # Food and dining
            'restaurant', 'restaurants', 'food', 'eat', 'dining', 'menu',
            'breakfast', 'lunch', 'dinner', 'snack', 'buffet', 'cafe', 'café',
            'coffee', 'tea', 'dessert', 'cuisine', 'halal', 'vegetarian',
            'vegan', 'seafood', 'steak', 'pizza', 'burger', 'sushi',
            'starbucks', 'mcdonald', 'kfc', 'subway', 'costa coffee',
            'tim hortons', 'dunkin', 'pizza hut', 'dominos', 'burger king',
            'near hotel', 'near conrad', 'near burj', 'near mall', 'close to',
            'indian', 'chinese', 'italian', 'arabic', 'lebanese', 'turkish',
            'thai', 'mexican', 'american', 'european', 'asian', 'mediterranean',
            'what time', 'opening hours', 'closing time', 'open until', 'close',
            'hours', 'schedule', 'open late', 'late night', 'open now',
            'shawarma', 'sharwarma', 'best shawarma', 'kebab', 'falafel',
            'hummus', 'best food', 'popular restaurants', 'must try food',
            
            # Shopping and commerce
            'buy', 'purchase', 'shopping', 'shop', 'store', 'market', 'souk',
            'gold', 'jewelry', 'jewellery', 'diamond', 'watch', 'perfume',
            'electronics', 'fashion', 'clothing', 'shoes', 'bags', 'accessories',
            'discount', 'sale', 'bargain', 'price', 'cost', 'cheap', 'expensive',
            'souvenirs', 'souvenir', 'gifts', 'memento', 'keepsake', 'local crafts',
            'baqala', 'baqalas', 'grocery', 'groceries', 'convenience store', 'supermarket',
            'hypermarket', 'mini market', 'corner shop', 'local shop', 'provisions',
            
            # Emergency and documents
            'lost', 'stolen', 'emergency', 'help', 'urgent', 'problem',
            'passport', 'visa', 'id', 'embassy', 'consulate', 'police',
            'report', 'crime', 'theft', 'accident', 'hospital', 'medical',
            'contact', 'phone', 'number', 'assistance', 'support',
            
            # Marriage and legal services
            'marriage', 'married', 'wedding', 'get married', 'civil marriage',
            'religious marriage', 'marriage certificate', 'marriage license',
            'wedding venues', 'marriage registration', 'legal marriage',
            
            # Tourism and travel
            'tourist', 'tourism', 'travel', 'trip', 'visit', 'vacation',
            'holiday', 'sightseeing', 'guide', 'tour', 'itinerary',
            'budget', 'cost', 'price', 'money', 'currency', 'exchange',
            'weather', 'climate', 'temperature', 'season', 'clothes',
            'culture', 'custom', 'tradition', 'etiquette', 'tip', 'advice',
            'museums', 'museum', 'gallery', 'art', 'history', 'heritage',
            'exhibition', 'cultural sites', 'historical', 'artifacts',
            'emirati culture', 'bedouin', 'traditional activities',
            
            # Hatta and day trips
            'hatta', 'hatta dam', 'heritage village', 'day trip', 'kayak',
            'kayaking', 'hiking', 'mountain biking', 'hajar mountains',
            'hatta heritage village', 'wadi', 'mountain trip',
            
            # Travel preparation and essentials
            'power', 'adapter', 'adapters', 'voltage', 'plug', 'electrical',
            'outlets', 'charger', 'charging', 'electronics', 'uk plug',
            'type g', 'converter', 'transformer', 'watts', 'volts',
            'packing', 'pack', 'bring', 'need', 'requirements', 'essentials',
            
            # Common areas suffixes
            'old dubai', 'new dubai'
        ]
        
        query_lower = query.lower()
        
        # Direct keyword matching
        if any(keyword in query_lower for keyword in dubai_keywords):
            return True
        
        # Check for hotel/place patterns that might be Dubai-related
        hotel_patterns = [
            'hotel in', 'hotels in', 'stay in', 'visit in', 'near ', 'around '
        ]
        
        # If it mentions hotels/places with location indicators, likely Dubai-related
        for pattern in hotel_patterns:
            if pattern in query_lower:
                # Look for any Dubai keywords after the pattern
                pattern_index = query_lower.find(pattern)
                remaining_text = query_lower[pattern_index:]
                if any(keyword in remaining_text for keyword in dubai_keywords):
                    return True
        
        return False

    def is_dubai_related_with_context(self, query, context=None):
        """Check if query is Dubai-related, considering conversation context"""
        # First check if the query itself is Dubai-related
        if self.is_dubai_related(query):
            return True
        
        # If not, check if this might be a follow-up question
        if context and context.get('chat_history'):
            recent_messages = context['chat_history'][-3:]  # Last 3 messages
            
            # Check if any recent message was Dubai-related
            for msg in recent_messages:
                if msg.get('content') and self.is_dubai_related(msg['content']):
                    # This appears to be a follow-up to a Dubai conversation
                    # Check if the current query is a typical follow-up pattern
                    follow_up_patterns = [
                        'what are the rates', 'how much', 'price', 'cost', 'rates', 'per night', 
                        'nightly rates', 'room rates', 'accommodation rates', 'for each of them',
                        'for all of them', 'for these hotels', 'for those hotels', 'each hotel',
                        'more information', 'tell me more', 'details', 'opening hours',
                        'how to get there', 'directions', 'contact', 'booking',
                        'availability', 'when', 'where exactly', 'address',
                        'which one', 'recommend', 'best option', 'compare',
                        'budget', 'cheap', 'expensive', 'affordable', 'luxury',
                        'family', 'kids', 'children', 'solo', 'group',
                        'weather', 'clothes', 'what to wear', 'season',
                        'culture', 'custom', 'etiquette', 'tip', 'advice',
                        'give more info', 'more info', 'more details', 'tell me about',
                        'info on', 'about the', 'what about', 'describe',
                        'the first', 'the second', 'the third', 'number 1', 'number 2', 'number 3',
                        '1', '2', '3', 'first one', 'second one', 'third one',
                        'option 1', 'option 2', 'option 3',
                        # Naming and terminology questions
                        'what is called', 'what are called', 'what is it called', 'what are they called',
                        'called what', 'names of', 'name of', 'what name', 'whats the name',
                        'what are the names', 'what is the name', 'called', 'name',
                        'terminology', 'term', 'terms', 'what do you call',
                        # Time and availability related
                        'is it open', 'are they open', 'open today', 'closed today',
                        'what time', 'hours', 'timings', 'timing', 'schedule',
                        'when do they open', 'when do they close', 'open now',
                        'operating hours', 'business hours', 'opening time',
                        'closing time', 'open on weekends', 'open tomorrow',
                        'is there', 'do they have', 'can i', 'how do i',
                        # Nationality follow-ups for visa questions
                        'i am', 'am from', 'citizen of', 'nationality is', 'passport',
                        'my country', 'from tunisia', 'from morocco', 'from egypt', 'from algeria'
                    ]
                    
                    query_lower = query.lower()
                    if any(pattern in query_lower for pattern in follow_up_patterns):
                        return True
        
        return False

    def get_response(self, user_query, context=None):
        """Generate response for user query with context"""
        
        # Quick Dubai-related check (simplified for performance)
        query_lower = user_query.lower()
        dubai_keywords = [
            'dubai', 'uae', 'emirates', 'itinerary', 'trip', 'plan', 'visit', 'travel', 
            'attractions', 'restaurant', 'shopping', 'transport',
            # Accommodation keywords
            'hotel', 'hotels', 'resort', 'resorts', 'accommodation', 'stay', 'staying',
            # Dubai area names
            'jumeirah', 'jumeriah', 'downtown', 'marina', 'jbr', 'deira', 'bur dubai',
            'difc', 'business bay', 'palm jumeirah', 'creek', 'souk', 'burj khalifa',
            'burj al arab', 'mall', 'airport', 'metro', 'taxi', 'emirate',
            # Travel requirements and services
            'insurance', 'visa', 'passport', 'requirements', 'documents', 'entry',
            'currency', 'exchange', 'money', 'cost', 'price', 'budget', 'weather',
            'climate', 'season', 'temperature', 'safety', 'emergency', 'health',
            'vaccination', 'medical', 'customs', 'duties', 'taxes'
        ]
        is_dubai_related = any(keyword in query_lower for keyword in dubai_keywords)
        
        if not is_dubai_related:
            return "I'm the Visit Dubai AI Agent, specialized in helping with Dubai Travel & Tourism related information only. How can I assist you with something about Dubai today? 🌆"
        
        # Use enhanced knowledge base for all queries
        is_complex_query = any(word in query_lower for word in ['itinerary', 'plan', 'days', 'trip', 'schedule'])
        
        try:
            # Build comprehensive context with knowledge base
            knowledge_context = ""
            
            # Add water parks information for water park queries
            if any(word in query_lower for word in ['water park', 'waterpark', 'water parks', 'waterparks', 'aquaventure', 'wild wadi', 'laguna', 'splash pad', 'yas waterworld']):
                water_parks_info = self.dubai_knowledge.knowledge_base.get("water_parks")
                if water_parks_info:
                    import json
                    knowledge_context += f"\n\nWATER PARKS DETAILED INFORMATION:\n{json.dumps(water_parks_info, indent=2)}"
            
            # Add location context if available
            location_context = ""
            if context and context.get('user_location'):
                location_context = f"\nUser Location: {context['user_location']}"
            
            # Use comprehensive system prompt with knowledge base
            full_prompt = self.system_prompt + knowledge_context
            user_prompt = f"{user_query}{location_context}"
            
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": full_prompt},
                    {"role": "user", "content": user_prompt}
                ],
                max_tokens=2000,
                temperature=0.1,
                timeout=30
            )
            
            if not response or not response.choices:
                return "I apologize, but I received an empty response. Please try again."
            
            content = response.choices[0].message.content
            if not content:
                return "I apologize, but the response was empty. Please try asking your Dubai question again."
            
            return content.strip()
            
        except Exception as e:
            error_msg = str(e)
            print(f"Dubai Agent Error: {error_msg}")
            
            # Provide helpful fallback responses
            if "timeout" in error_msg.lower() or "timed out" in error_msg.lower():
                if is_complex_query:
                    return self._get_fallback_itinerary(user_query)
                else:
                    return "I'm taking longer than usual to respond. Please try your question again, and I'll provide you with helpful Dubai information."
            elif "rate limit" in error_msg.lower():
                return "I'm currently experiencing high demand. Please wait a moment and try your question again."
            elif "authentication" in error_msg.lower() or "api key" in error_msg.lower():
                return "I'm having trouble connecting to the AI service. Please try again in a moment."
            else:
                return f"I apologize for the technical difficulty. Please try asking your Dubai question again. Error: {type(e).__name__}"
    
    def _get_fallback_itinerary(self, query):
        """Provide fallback itinerary when AI service is unavailable"""
        query_lower = query.lower()
        
        if "couple" in query_lower and ("5 day" in query_lower or "5-day" in query_lower):
            return """# 🌆 5-Day Dubai Itinerary for Couples

## **Day 1: Iconic Landmarks**
**Morning (9:00-12:00):** Visit Burj Khalifa observation deck (Level 124+125) - AED 149-179
**Afternoon (12:00-17:00):** Explore Dubai Mall, Dubai Aquarium - AED 120
**Evening (18:00-21:00):** Dubai Fountain Show (free) + dinner at Dubai Mall

## **Day 2: Beach & Heritage** 
**Morning (8:00-12:00):** Al Fahidi Historical District + Dubai Museum - AED 3
**Afternoon (13:00-17:00):** Gold & Spice Souks + Dubai Creek
**Evening (17:30-21:00):** Jumeirah Beach + Burj Al Arab views

## **Day 3: Modern Dubai**
**Morning (9:00-13:00):** Palm Jumeirah + Atlantis (exterior) - Monorail AED 25
**Afternoon (14:00-18:00):** Dubai Marina Walk + Marina Mall
**Evening (18:30-22:00):** JBR Beach + The Walk dining

## **Day 4: Adventure**
**Morning (9:00-13:00):** Desert Safari booking + Dubai Frame - AED 52
**Afternoon (14:00-18:00):** Dubai Mall + At.mosphere lunch (optional)
**Evening (18:30-23:00):** Desert Safari with BBQ - AED 150-300

## **Day 5: Relaxation**
**Morning (10:00-14:00):** Spa treatment or beach time
**Afternoon (15:00-18:00):** Last-minute shopping at Mall of Emirates
**Evening (19:00-22:00):** Farewell dinner at a rooftop restaurant

**Budget:** AED 1,500-3,000 per couple | **Transport:** Metro + occasional taxis
**Tips:** Book Burj Khalifa in advance, carry sunscreen, dress modestly for heritage sites."""
        
        return "I apologize, I'm experiencing technical difficulties generating your custom itinerary. Please try your request again, and I'll provide you with detailed Dubai travel recommendations."

    def validate_response(self, response):
        """Validate that response is appropriate and Dubai-focused"""
        if not response or len(response.strip()) < 10:
            return False
        
        # Check if response redirects non-Dubai questions appropriately
        redirect_phrases = [
            "specialized in helping with Dubai",
            "Dubai-related information only"
        ]
        
        # If it's a redirect response, it's valid
        if any(phrase in response for phrase in redirect_phrases):
            return True
        
        # For regular responses, check if they contain Dubai-related content
        dubai_indicators = ['Dubai', 'UAE', 'Emirates', 'AED', 'Dirham']
        return any(indicator in response for indicator in dubai_indicators)
