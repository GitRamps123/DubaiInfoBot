import os
import json
import re
import time
import hashlib
from datetime import datetime, timedelta
from openai import OpenAI
from dubai_knowledge import DubaiKnowledge
from web_enhancement import DubaiWebEnhancer
from traveler_personas import TravelerPersonas

class ResponseCache:
    """Caches OpenAI responses to reduce API calls and costs"""
    
    def __init__(self, ttl_hours=24):
        self.cache = {}
        self.ttl_seconds = ttl_hours * 3600
        
    def _generate_key(self, query, location_context=""):
        """Generate cache key from query and location"""
        combined = f"{query.lower().strip()}|{location_context.lower().strip()}"
        return hashlib.md5(combined.encode()).hexdigest()
    
    def get(self, query, location_context=""):
        """Get cached response if available and not expired"""
        key = self._generate_key(query, location_context)
        
        if key in self.cache:
            cached_data = self.cache[key]
            age = time.time() - cached_data['timestamp']
            
            if age < self.ttl_seconds:
                print(f"[CACHE HIT] Returning cached response (age: {age/60:.1f} min)")
                return cached_data['response']
            else:
                # Expired, remove from cache
                del self.cache[key]
                print(f"[CACHE EXPIRED] Removed stale entry (age: {age/3600:.1f} hours)")
        
        print(f"[CACHE MISS] No cached response found")
        return None
    
    def set(self, query, location_context, response):
        """Cache a response"""
        key = self._generate_key(query, location_context)
        self.cache[key] = {
            'response': response,
            'timestamp': time.time()
        }
        print(f"[CACHE SET] Cached response for query (total cached: {len(self.cache)})")
    
    def clear_old_entries(self):
        """Remove expired entries to prevent memory bloat"""
        now = time.time()
        expired_keys = [
            key for key, data in self.cache.items()
            if now - data['timestamp'] > self.ttl_seconds
        ]
        for key in expired_keys:
            del self.cache[key]
        if expired_keys:
            print(f"[CACHE CLEANUP] Removed {len(expired_keys)} expired entries")

class ResourceProtection:
    """Protects the agent from resource-intensive requests"""
    
    def __init__(self):
        # Rate limiting storage
        self.request_history = {}
        
        # Resource limits
        self.MAX_REQUEST_LENGTH = 1000  # characters
        self.MAX_RESPONSE_LENGTH = 2000  # characters  
        self.MAX_REQUESTS_PER_MINUTE = 15
        self.MAX_REQUESTS_PER_HOUR = 100
        
        # Complexity thresholds
        self.COMPLEXITY_SCORE_LIMIT = 5  # More sensitive threshold
        
    def estimate_tokens(self, text):
        """Rough token estimation: ~4 characters per token"""
        return len(text) // 4
    
    def calculate_complexity_score(self, query):
        """Calculate complexity score for resource-intensive patterns"""
        query_lower = query.lower()
        score = 0
        
        # Long itinerary patterns
        itinerary_patterns = [
            r'\b(\d+)\s*(day|days|week|weeks)\b',  # Multi-day requests
            r'\bitinerary\b.*\b(\d+)\s*(day|days)\b',
            r'\bplan.*\b(\d+)\s*(day|days|week|weeks)\b',
            r'\bschedule.*\b(\d+)\s*(day|days)\b'
        ]
        
        for pattern in itinerary_patterns:
            matches = re.findall(pattern, query_lower)
            for match in matches:
                days = int(match[0]) if match[0].isdigit() else 1
                score += min(days * 0.5, 3)  # Cap at 3 points per pattern
        
        # Group size patterns  
        group_patterns = [
            r'\b(\d+)\s*(people|person|persons|travelers|guests|adults|kids|children)\b',
            r'\bgroup\s*of\s*(\d+)\b',
            r'\bfamily\s*of\s*(\d+)\b',
            r'\b(\d+)\s*member\b'
        ]
        
        for pattern in group_patterns:
            matches = re.findall(pattern, query_lower)
            for match in matches:
                size = int(match[0]) if isinstance(match, tuple) and match[0].isdigit() else int(match) if match.isdigit() else 1
                if size > 10:
                    score += 2
                elif size > 5:
                    score += 1
        
        # Multi-step generation patterns
        multi_step_keywords = [
            'detailed', 'comprehensive', 'complete', 'full list', 'everything about',
            'all options', 'every', 'extensive', 'thorough', 'in-depth',
            'step by step', 'breakdown', 'analysis', 'comparison'
        ]
        
        for keyword in multi_step_keywords:
            if keyword in query_lower:
                score += 0.5
        
        # Length-based scoring
        if len(query) > 500:
            score += 2
        elif len(query) > 200:
            score += 1
            
        return score
    
    def check_rate_limit(self, session_id="default"):
        """Check if request is within rate limits"""
        now = datetime.now()
        
        if session_id not in self.request_history:
            self.request_history[session_id] = []
        
        # Clean old requests (older than 1 hour)
        cutoff_time = now - timedelta(hours=1)
        self.request_history[session_id] = [
            req_time for req_time in self.request_history[session_id] 
            if req_time > cutoff_time
        ]
        
        # Check hourly limit
        if len(self.request_history[session_id]) >= self.MAX_REQUESTS_PER_HOUR:
            return False, "Rate limit exceeded: too many requests this hour. Please try again later."
        
        # Check per-minute limit
        minute_ago = now - timedelta(minutes=1)
        recent_requests = [
            req_time for req_time in self.request_history[session_id] 
            if req_time > minute_ago
        ]
        
        if len(recent_requests) >= self.MAX_REQUESTS_PER_MINUTE:
            return False, "Rate limit exceeded: too many requests per minute. Please wait a moment."
        
        # Add current request
        self.request_history[session_id].append(now)
        return True, None
    
    def validate_request(self, query, session_id="default"):
        """Validate request against all protection rules - RE-ENABLED FOR COST CONTROL"""
        # Check rate limits
        rate_ok, rate_msg = self.check_rate_limit(session_id)
        if not rate_ok:
            return False, rate_msg
        
        # Check query length
        if len(query) > self.MAX_REQUEST_LENGTH:
            return False, f"Your query is too long ({len(query)} characters). Please keep it under {self.MAX_REQUEST_LENGTH} characters."
        
        # Check complexity score for resource-intensive queries
        complexity = self.calculate_complexity_score(query)
        if complexity > self.COMPLEXITY_SCORE_LIMIT:
            return False, "Your request appears to be very resource-intensive. For detailed trip planning with Trip Planner premium feature, please use a more focused question or break it into smaller parts."
        
        return True, None
    
    def limit_response_length(self, response):
        """Limit response length to prevent excessive token usage - RE-ENABLED FOR COST CONTROL"""
        # Allow reasonable response lengths
        if len(response) <= self.MAX_RESPONSE_LENGTH:
            return response
        
        # Truncate and add notice
        truncated = response[:self.MAX_RESPONSE_LENGTH]
        # Find last complete sentence
        last_period = truncated.rfind('.')
        last_newline = truncated.rfind('\n')
        cutoff = max(last_period, last_newline)
        
        if cutoff > self.MAX_RESPONSE_LENGTH * 0.8:  # If we can cut at a good point
            truncated = truncated[:cutoff + 1]
        
        return truncated + "\n\n[Response truncated for efficiency. For detailed trip planning, please use the Trip Planner premium feature.]"

class DubaiAgent:
    def __init__(self):
        # the newest OpenAI model is "gpt-5" which was released August 7, 2025.
        # do not change this unless explicitly requested by the user
        self.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        self.model = "gpt-4o-mini"  # Using faster mini model for speed
        self.dubai_knowledge = DubaiKnowledge()
        self.web_enhancer = DubaiWebEnhancer()
        self.persona_detector = TravelerPersonas()
        
        # Resource protection for cost-effectiveness and reliability
        self.resource_protection = ResourceProtection()
        
        # Response caching for performance - reduces OpenAI API costs
        self.response_cache = ResponseCache(ttl_hours=24)
        
        self.system_prompt = """You are the Visit Dubai AI Agent, specialized in Dubai & UAE travel information.

SCOPE: Assume ALL user queries are about Dubai unless they explicitly mention another destination. 

CONTEXT INTERPRETATION:
- For ambiguous or brief questions (e.g., "plan a 30 day trip", "best hotels", "things to do"), assume they mean Dubai
- Only treat other destinations when explicitly mentioned (e.g., "plan a trip to Bali", "hotels in London")
- For clearly non-Dubai destinations: "I'm the Visit Dubai AI Agent, specialized in helping with Dubai Travel & Tourism related information only. How can I assist you with something about Dubai today?"

ACCURACY RULES:
- Never provide embassy contact details unless in knowledge base
- Never mention closed attractions (e.g., Bollywood Parks Dubai closed 2023)
- Include practical details: timings, prices, addresses when relevant
- For uncertain info, advise checking official websites

CONTACT INFORMATION REQUIREMENT:
- ALWAYS provide specific contact information when available: websites, phone numbers, addresses, hours
- NEVER use generic phrases like "Check their website" or "Visit their website for more details"
- When recommending restaurants, include: full address, phone number, website URL, operating hours, and specialties
- If specific contact details are available in the knowledge base, provide them completely

TOPICS: Dining, shopping, healthcare, government services, entertainment, transportation, tourism, attractions, culture, business, accommodation.

PERSONA ADAPTATION:
- Budget travelers: Focus on affordable options, public transport, free attractions
- Luxury travelers: Premium venues, VIP services, high-end experiences
- Families: Child-friendly venues, safety, accessibility
- Business: DIFC/Business Bay areas, meeting venues, efficient transport
- First-time visitors: Must-see attractions, basic orientation
- Repeat visitors: Hidden gems, new developments

RESPONSE FORMAT: Comprehensive and detailed responses with organized information, practical details, helpful suggestions, and complete contact information. For complex queries like itineraries or extensive planning, provide thorough, step-by-step guidance with all requested details."""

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
            # Common visitor services and travel queries
            r'\b(airport|arrival|departure|luggage|baggage|hotel|accommodation|restaurant|food|eat|dining|shopping|buy|currency|money|exchange)\b',
            # Travel to Dubai patterns (including common misspellings and flexible matching)
            r'\b(travel|travell|tavel|travelling|traveling|travling|trip|visit|visiting|go|going|come|coming|fly|flying|flight|flights)\s+to\s+dubai\b',
            r'\bhow\s+(do|can)\s+(i|we)\s+(travel|travell|tavel|get|go|come|fly)\s+.*?dubai\b',
            r'\b(travel|travell|tavel|trip|visit|flight|flights|plane|plane?\s*tickets?)\s+.*(dubai|uae|emirates)\b',
            # Additional flexible patterns for travel queries
            r'\bhow.*?(travel|travell|tavel|get|go|come|fly).*?dubai\b',
            r'\bdubai.*?(travel|travell|tavel|trip|flight|flights|plane|visit)\b',
            
            # PLANNING AND ITINERARY PATTERNS - Resource-intensive but Dubai-related
            r'\b(plan|planning|create|make|design|build)\s*.*?\b(itinerary|schedule|trip|tour|visit)\s*.*?dubai\b',
            r'\b(comprehensive|detailed|complete)\s*.*?\bdubai\b',
            r'\b.*?dubai.*?\b(itinerary|schedule|plan|guide|breakdown)\b',
            r'\b(group|family|people|person|travelers).*?dubai\b',
            r'\bdubai.*?(group|family|people|person|travelers)\b',
            
            # UAE REGIONAL ATTRACTIONS - Common Dubai visitor destinations
            r'\b(can|could|may|might|would|should|how).*?(visit|see|go to|get to|travel to|trip to)\s*.*(louvre|louvr|louvre abu dhabi|abu dhabi louvre)\b',
            r'\blouvre\b(?!.*paris)',  # Louvre without Paris context = Abu Dhabi Louvre  
            r'\b(can|could|may|might|would|should|how).*?(visit|see|go to|get to|travel to|trip to)\s*.*yas island\b',
            r'\byas island\b',
            r'\b(ferrari world|yas waterworld|warner bros|warner brothers|yas marina|yas mall)\b',
            r'\b(can|could|may|might|would|should|how).*?(visit|see|go to|get to|travel to|trip to)\s*.*(sheikh zayed mosque|grand mosque|white mosque)\b',
            r'\bsheikh zayed mosque\b',
            r'\b(can|could|may|might|would|should|how).*?(visit|see|go to|get to|travel to|trip to)\s*.*(theme park|theme parks|water park|amusement park)\b',
            r'\b(saadiyat island|cultural district|emirates palace|qasr al hosn|al ain|hatta)\b'
        ]
        
        # Check for negative geolocation (other cities/countries explicitly mentioned)
        # Note: Abu Dhabi is excluded from this list as it's relevant to Dubai visitors  
        negative_locations = [
            r'\bin\s+(doha|qatar|riyadh|jeddah|saudi|london|paris|new york|mumbai|delhi|cairo|istanbul|beirut|amman|kuwait|bahrain|muscat|oman)\b',
            r'\b(doha|qatar|riyadh|jeddah|saudi|london|paris|new york|mumbai|delhi|cairo|istanbul|beirut|amman|kuwait|bahrain|muscat|oman)\s+(taxi|airport|hotel|restaurant)\b',
            # Specific exclusions for non-UAE regional queries  
            r'\bin\s+(sharjah|ajman|ras al khaimah|fujairah|umm al quwain)\s+(only|specifically|not dubai|instead of dubai)\b'
        ]
        
        import re
        
        # If query explicitly mentions other locations, redirect
        for neg_pattern in negative_locations:
            if re.search(neg_pattern, query_lower):
                return False
        
        # If query contains essential visitor patterns without other locations, treat as Dubai
        for essential_pattern in essential_patterns:
            if re.search(essential_pattern, query_lower):
                # Pattern matched for Dubai-related query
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
            # Travel and trip planning
            'travel', 'trip', 'visit', 'journey', 'traveling', 'travelling', 'vacation', 'holiday', 'tour', 'touring', 'explore', 'exploring',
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
            'soho garden', 'soho', 'ce la vie', 'cé la vie', 'skybar', 'zero gravity',
            'white dubai', 'atmosphere bar', 'buddha bar', 'penthouse', 'cavalli lounge',
            'mint leaf', 'observatory bar', 'eve', 'drai\'s', 'aer', 'blu sky',
            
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
        """Check if query is Dubai-related, using new assumption-based approach"""
        # NEW APPROACH: Assume ALL queries are Dubai-related unless they explicitly mention another destination
        
        query_lower = query.lower()
        
        # Check for explicit non-Dubai destinations
        explicit_non_dubai_patterns = [
            r'\b(plan|planning|visit|visiting|go to|going to|travel to|trip to|book|booking)\s+.*?\b(london|paris|new york|tokyo|bangkok|bali|singapore|mumbai|delhi|cairo|istanbul|madrid|rome|barcelona|amsterdam|berlin|moscow|sydney|melbourne|toronto|vancouver|los angeles|san francisco|chicago|miami|las vegas)\b',
            r'\bin\s+(london|paris|new york|tokyo|bangkok|bali|singapore|mumbai|delhi|cairo|istanbul|madrid|rome|barcelona|amsterdam|berlin|moscow|sydney|melbourne|toronto|vancouver|los angeles|san francisco|chicago|miami|las vegas)\b',
            r'\b(london|paris|new york|tokyo|bangkok|bali|singapore|mumbai|delhi|cairo|istanbul|madrid|rome|barcelona|amsterdam|berlin|moscow|sydney|melbourne|toronto|vancouver|los angeles|san francisco|chicago|miami|las vegas)\s+(hotel|hotels|restaurant|restaurants|flight|flights|attraction|attractions|tour|tours)\b'
        ]
        
        # Only reject if explicitly mentioning non-Dubai destinations
        for pattern in explicit_non_dubai_patterns:
            if re.search(pattern, query_lower):
                print(f"DEBUG-CONTEXT: Explicit non-Dubai destination detected: {query}")
                return False
        
        # For all other queries, assume Dubai context
        print(f"DEBUG-CONTEXT: Assuming Dubai context for query: {query}")
        return True
        
        # OLD CODE BELOW - kept for reference but not executed
        """
        # First check if the query itself is Dubai-related
        is_related = self.is_dubai_related(query)
        if is_related:
            return True
        
        # If not, check if this might be a follow-up question
        if context and context.get('chat_history'):
            recent_messages = context['chat_history'][-3:]  # Last 3 messages
            print(f"DEBUG-CONTEXT: Checking follow-up patterns. Recent messages: {len(recent_messages)}")
            
            # Check if any recent message was Dubai-related
            for msg in recent_messages:
                if msg.get('content') and self.is_dubai_related(msg['content']):
                    print(f"DEBUG-CONTEXT: Found Dubai-related recent message: '{msg.get('content')}'")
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
                        # Venue-specific follow-ups
                        'more on', 'more about', 'tell me about', 'info on', 'details about',
                        'soho garden', 'soho', 'ce la vie', 'cé la vie', 'skybar', 'zero gravity',
                        'white dubai', 'atmosphere', 'buddha bar', 'penthouse', 'observatory',
                        'eve', 'aer', 'blu sky', 'mint leaf', 'cavalli', 'drai\'s',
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
                        print(f"DEBUG-CONTEXT: Found follow-up pattern match for: '{query}'")
                        return True
        
        print(f"DEBUG-CONTEXT: Query '{query}' determined to be NOT Dubai-related")
        return False
        """

    def get_response(self, user_query, context=None):
        """Generate response for user query with context"""
        
        # RESOURCE PROTECTION: Validate request before processing
        session_id = context.get('session_id', 'default') if context else 'default'
        is_valid, protection_msg = self.resource_protection.validate_request(user_query, session_id)
        if not is_valid:
            return protection_msg
        
        # Check cache first to reduce OpenAI API calls (COST OPTIMIZATION)
        location_str = context.get('user_location', '') if context else ''
        location_str = location_str if location_str else ''  # Ensure not None
        cached_response = self.response_cache.get(user_query, location_str)
        if cached_response:
            return cached_response
        
        # Use comprehensive Dubai-related check with context awareness
        if not self.is_dubai_related_with_context(user_query, context):
            return "I'm the Visit Dubai AI Agent, specialized in helping with Dubai Travel & Tourism related information only. How can I assist you with something about Dubai today? 🌆"
        
        # Use enhanced knowledge base for all queries
        query_lower = user_query.lower()
        is_complex_query = any(word in query_lower for word in ['itinerary', 'plan', 'days', 'trip', 'schedule'])
        
        try:
            # Build comprehensive context with enhanced knowledge base
            knowledge_context = ""
            
            # CRITICAL FIX: Always get relevant info from enhanced knowledge base
            relevant_knowledge = self.dubai_knowledge.get_relevant_info(user_query, context)
            if relevant_knowledge:
                knowledge_context += f"\n\nENHANCED DUBAI KNOWLEDGE 2025:\n{relevant_knowledge}\n"
                print(f"DEBUG: Enhanced knowledge retrieved - {len(relevant_knowledge)} characters")
            
            # Add water parks information for water park queries (optimized format)
            if any(word in query_lower for word in ['water park', 'waterpark', 'water parks', 'waterparks', 'aquaventure', 'wild wadi', 'laguna', 'splash pad', 'yas waterworld']):
                water_parks_info = self.dubai_knowledge.knowledge_base.get("water_parks")
                if water_parks_info:
                    # Format compactly instead of full JSON dump
                    knowledge_context += "\n\nWATER PARKS INFO:\n"
                    for park_name, park_data in water_parks_info.items():
                        knowledge_context += f"{park_name}: {park_data.get('location', '')}, {park_data.get('timings', '')}, Adults: {park_data.get('pricing', {}).get('adults', '')}, Children: {park_data.get('pricing', {}).get('children', '')}, Features: {', '.join(park_data.get('features', [])[:3])}\n"
            
            # Add visa and government services for visa-related queries
            if any(word in query_lower for word in ['visa', 'gdrfa', 'tourist visa', 'entry visa', 'overstay', 'sponsor', 'embassy', 'government services', 'application process']):
                gov_services = self.dubai_knowledge.knowledge_base.get("government_services")
                if gov_services:
                    import json
                    knowledge_context += f"\n\nVISA & GOVERNMENT SERVICES 2025:\n{json.dumps(gov_services, indent=2)}"
            
            # Add social media and Instagram spots for photography queries
            if any(word in query_lower for word in ['instagram', 'photo', 'photography', 'social media', 'hashtag', 'instagrammable', 'picture', 'selfie']):
                social_spots = self.dubai_knowledge.knowledge_base.get("social_media_hotspots")
                if social_spots:
                    import json
                    knowledge_context += f"\n\nINSTAGRAM & PHOTOGRAPHY SPOTS:\n{json.dumps(social_spots, indent=2)}"
            
            # Add stopover experiences for layover queries
            if any(word in query_lower for word in ['layover', 'stopover', 'transit', 'connecting flight', '12 hours', '24 hours', '48 hours', '72 hours', 'airport', 'celebrity', 'martin lawrence', 'budget challenge']):
                stopover_info = self.dubai_knowledge.knowledge_base.get("stopover_experiences")
                if stopover_info:
                    import json
                    knowledge_context += f"\n\nSTOPOVER & LAYOVER EXPERIENCES:\n{json.dumps(stopover_info, indent=2)}"
            
            # Add music and arts scene for cultural queries
            if any(word in query_lower for word in ['music', 'arts', 'culture', 'alserkal', 'gallery', 'concert', 'performance', 'david guetta', 'hans zimmer', 'creative', 'cultural district']):
                music_arts = self.dubai_knowledge.knowledge_base.get("music_arts_scene")
                if music_arts:
                    import json
                    knowledge_context += f"\n\nMUSIC & ARTS SCENE:\n{json.dumps(music_arts, indent=2)}"
            
            # Add location context if available
            location_context = ""
            if context and context.get('user_location'):
                location_context = f"\nUser Location: {context['user_location']}"
            
            # Use comprehensive system prompt with knowledge base
            full_prompt = self.system_prompt + knowledge_context
            user_prompt = f"{user_query}{location_context}"
            
            # Generate response with auto-continue logic for long responses
            full_content = ""
            continue_count = 0
            max_continues = 3
            
            while continue_count <= max_continues:
                if continue_count == 0:
                    # First request
                    current_messages = [
                        {"role": "system", "content": full_prompt},
                        {"role": "user", "content": user_prompt}
                    ]
                else:
                    # Continuation request
                    current_messages = [
                        {"role": "system", "content": full_prompt},
                        {"role": "user", "content": user_prompt},
                        {"role": "assistant", "content": full_content},
                        {"role": "user", "content": "Continue where you left off. Do not repeat previous content."}
                    ]
                
                response = self.client.chat.completions.create(
                    model=self.model,
                    messages=current_messages,
                    max_tokens=2000,  # Increased for longer responses
                    temperature=0.1,
                    timeout=120  # Extended timeout for complex itinerary requests
                )
                
                if not response or not response.choices:
                    if continue_count == 0:
                        return "I apologize, but I received an empty response. Please try again."
                    else:
                        break  # Return what we have so far
                
                content = response.choices[0].message.content
                finish_reason = response.choices[0].finish_reason
                usage = response.usage
                
                # Debug logging
                print(f"RESPONSE DEBUG - Continue #{continue_count}")
                print(f"  Content length: {len(content) if content else 0}")
                print(f"  Finish reason: {finish_reason}")
                print(f"  Tokens used: {usage.completion_tokens if usage else 'N/A'}")
                
                if not content:
                    if continue_count == 0:
                        return "I apologize, but the response was empty. Please try asking your Dubai question again."
                    else:
                        break  # Return what we have so far
                
                # Add content to full response
                if continue_count == 0:
                    full_content = content
                else:
                    full_content += content
                
                # Check if we need to continue
                if finish_reason == "stop":
                    print(f"  ✅ Response complete (finish_reason: stop)")
                    break
                elif finish_reason == "length":
                    print(f"  🔄 Response truncated, attempting continuation...")
                    continue_count += 1
                    continue
                else:
                    print(f"  ⚠️  Unknown finish_reason: {finish_reason}, stopping")
                    break
            
            content = full_content
            
            print(f"FINAL RESPONSE DEBUG:")
            print(f"  Total length: {len(content)}")
            print(f"  Continuations used: {continue_count}")
            print(f"  Response ends with: '{content[-100:] if len(content) > 100 else content}'")
            
            if not content:
                return "I apologize, but the response was empty. Please try asking your Dubai question again."
            
            # Cache the response for future use (COST OPTIMIZATION)
            response_text = content.strip()
            self.response_cache.set(user_query, location_str, response_text)
            
            # Periodic cache cleanup to prevent memory bloat (every 50 entries)
            cache_size = len(self.response_cache.cache)
            if cache_size >= 50 and cache_size % 50 == 0:
                print(f"[CACHE CLEANUP] Triggering cleanup at {cache_size} entries")
                self.response_cache.clear_old_entries()
            
            # Apply resource protection length limit before returning
            return self.resource_protection.limit_response_length(response_text)
            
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
