import streamlit as st
from dubai_agent import DubaiAgent
from location_service import LocationService
import streamlit.components.v1 as components
import json
import os
import re
import logging

logger = logging.getLogger(__name__)

# Import authentication components
from auth_ui import get_auth_ui, get_current_user, is_user_authenticated
from database import init_database

# Import legal compliance components
from legal_footer import render_legal_footer_with_modals
from cookie_consent import show_cookie_banner

# Import payment components
from payment_ui import (
    get_payment_ui, 
    handle_payment_callbacks, 
    is_user_premium, 
    show_pricing_page,
    show_subscription_management,
    get_subscription_badge
)
from trip_planner import TripPlanner

# Import security components
from security_middleware import get_security_middleware, inject_security_headers, secure_request_context
from security_monitor import get_security_monitor
from activity_tracker import get_activity_tracker
from security_dashboard import render_security_dashboard

# Configure page
st.set_page_config(
    page_title="Visit Dubai AI Agent",
    page_icon="🌆",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize database, authentication, and security systems
@st.cache_resource
def initialize_systems():
    """Initialize authentication system, database, and security monitoring."""
    try:
        # Initialize database
        init_database()
        
        # Initialize security components
        security_monitor = get_security_monitor()
        activity_tracker = get_activity_tracker()
        security_middleware = get_security_middleware()
        
        # Inject security headers early
        inject_security_headers()
        
        return True
    except Exception as e:
        st.error(f"Failed to initialize systems: {e}")
        return False

# Initialize all systems
systems_initialized = initialize_systems()

# Landing page functionality
def show_landing_page():
    """Display the static landing page content within Streamlit"""
    
    # SEO Meta Tags - Inject into head using JavaScript
    components.html("""
    <script>
    (function() {
        const metaTags = [
            { name: 'description', content: 'Your intelligent travel companion for exploring Dubai and the UAE. Get personalized recommendations, plan your perfect trip, and discover hidden gems with AI-powered assistance.' },
            { name: 'keywords', content: 'Dubai travel, Dubai AI assistant, Dubai trip planner, Dubai tourism, UAE travel guide, Dubai attractions, Dubai hotels, Dubai itinerary' },
            { property: 'og:title', content: 'Visit Dubai AI Agent - Your Intelligent Travel Companion' },
            { property: 'og:description', content: 'Get personalized recommendations, plan your perfect trip, and discover hidden gems with AI-powered assistance' },
            { property: 'og:image', content: 'https://img.andrewprokos.com/DUBAI-CREEK-SUNSET-PANORAMA-6757-1200PX.jpg' },
            { property: 'og:type', content: 'website' },
            { name: 'twitter:card', content: 'summary_large_image' },
            { name: 'twitter:title', content: 'Visit Dubai AI Agent' },
            { name: 'twitter:description', content: 'Your intelligent travel companion for exploring Dubai and the UAE' },
            { name: 'twitter:image', content: 'https://img.andrewprokos.com/DUBAI-CREEK-SUNSET-PANORAMA-6757-1200PX.jpg' }
        ];
        
        metaTags.forEach(tag => {
            const meta = document.createElement('meta');
            if (tag.name) meta.setAttribute('name', tag.name);
            if (tag.property) meta.setAttribute('property', tag.property);
            meta.setAttribute('content', tag.content);
            document.head.appendChild(meta);
        });
    })();
    </script>
    """, height=0)
    
    # Custom CSS for landing page styling - Gold & Black theme with gap fixes
    st.markdown("""
    <style>
    /* Remove gaps at top - hide Streamlit header and reduce padding */
    header[data-testid="stHeader"] {
        display: none !important;
    }
    
    .main .block-container {
        padding-top: 0rem !important;
        padding-bottom: 1rem !important;
        max-width: 100% !important;
    }
    
    section[data-testid="stSidebar"] > div {
        padding-top: 1rem !important;
    }
    
    .hero-image-container {
        margin-top: 0 !important;
        margin-bottom: 30px;
        border-radius: 15px;
        overflow: hidden;
        border: 3px solid #D4AF37;
        box-shadow: 0 10px 30px rgba(212, 175, 55, 0.3);
    }
    
    .hero-image-container img {
        margin-top: 0 !important;
        padding-top: 0 !important;
    }
    .landing-hero {
        text-align: center;
        padding: 60px 20px;
        background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%);
        border-radius: 10px;
        color: white;
        margin-bottom: 40px;
        border: 2px solid rgba(212, 175, 55, 0.3);
    }
    .landing-hero h1 {
        font-size: 3em;
        margin-bottom: 20px;
        background: linear-gradient(135deg, #D4AF37, #f4e5b2);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
    }
    .landing-hero p {
        font-size: 1.3em;
        margin-bottom: 30px;
        color: rgba(255,255,255,0.9);
    }
    .feature-card {
        padding: 30px;
        background: rgba(26, 26, 46, 0.6);
        border: 1px solid rgba(212, 175, 55, 0.2);
        border-radius: 10px;
        box-shadow: 0 2px 10px rgba(212, 175, 55, 0.1);
        margin-bottom: 20px;
        text-align: center;
        transition: all 0.3s ease;
    }
    .feature-card:hover {
        border-color: #D4AF37;
        transform: translateY(-5px);
        box-shadow: 0 8px 20px rgba(212, 175, 55, 0.3);
    }
    .feature-card h3 {
        background: linear-gradient(135deg, #D4AF37, #f4e5b2);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        margin-bottom: 15px;
    }
    .feature-card p {
        color: rgba(255, 255, 255, 0.8);
    }
    .cta-button {
        background: linear-gradient(135deg, #D4AF37, #f4e5b2);
        color: #1a1a2e;
        padding: 15px 40px;
        font-size: 1.2em;
        border-radius: 30px;
        text-decoration: none;
        display: inline-block;
        margin-top: 20px;
        font-weight: bold;
    }
    /* Override Streamlit's default button styling */
    .stButton > button {
        background: linear-gradient(135deg, #D4AF37, #f4e5b2) !important;
        color: #1a1a2e !important;
        border: none !important;
        font-weight: bold !important;
        font-size: 1.5em !important;
        padding: 1rem 3rem !important;
        height: 70px !important;
        transition: all 0.3s ease !important;
        border-radius: 35px !important;
        box-shadow: 0 5px 15px rgba(212, 175, 55, 0.3) !important;
    }
    .stButton > button:hover {
        transform: translateY(-3px) !important;
        box-shadow: 0 12px 25px rgba(212, 175, 55, 0.5) !important;
    }
    </style>
    """, unsafe_allow_html=True)
    
    # Hero Image - Dubai Creek Sunset Panorama with accessibility
    st.markdown('<div class="hero-image-container" role="img" aria-label="Stunning Dubai Creek sunset panorama featuring traditional architecture and modern skyline">', unsafe_allow_html=True)
    st.image(
        "https://img.andrewprokos.com/DUBAI-CREEK-SUNSET-PANORAMA-6757-1200PX.jpg",
        caption="Explore Dubai with AI - Your Journey Begins Here",
        width="stretch"
    )
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Hero section
    st.markdown("""
    <div class="landing-hero">
        <h1>🏙️ Visit Dubai AI Agent</h1>
        <p>Your intelligent travel companion for exploring Dubai and the UAE</p>
        <p style="font-size: 1em; opacity: 0.9;">Get personalized recommendations, plan your perfect trip, and discover hidden gems with AI-powered assistance</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Video Section - Dubai Promo (Working URL)
    st.markdown("""
    <h3 style="text-align: center; margin: 30px 0 20px 0;">
        <span style="background: linear-gradient(135deg, #D4AF37, #f4e5b2); -webkit-background-clip: text; -webkit-text-fill-color: transparent; background-clip: text;">
            🎥 Experience Dubai in Motion
        </span>
    </h3>
    """, unsafe_allow_html=True)
    st.video("https://www.youtube.com/watch?v=2bLBm2ieSbU")
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Features section
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        <div class="feature-card">
            <h3>🤖 AI-Powered Chat</h3>
            <p>Ask anything about Dubai - from dining recommendations to cultural insights. Get instant, personalized responses tailored to your location and interests.</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="feature-card">
            <h3>🗓️ Trip Planning</h3>
            <p>Create detailed itineraries with day-by-day schedules, budget optimization, and interactive customization for the perfect Dubai experience.</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div class="feature-card">
            <h3>📍 Location-Aware</h3>
            <p>Get suggestions based on your current location in Dubai. Discover nearby attractions, restaurants, and activities wherever you are.</p>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("""
    <h2 style="text-align: center; margin: 40px 0 30px 0;">
        <span style="background: linear-gradient(135deg, #D4AF37, #f4e5b2); -webkit-background-clip: text; -webkit-text-fill-color: transparent; background-clip: text;">
            💫 Why Choose Our Dubai AI Agent?
        </span>
    </h2>
    """, unsafe_allow_html=True)
    
    # Why Choose section
    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown("""
        <div style="text-align: center; padding: 20px; background: rgba(26, 26, 46, 0.4); border-radius: 10px; border: 1px solid rgba(212, 175, 55, 0.2); margin-bottom: 20px;">
            <h4 style="color: #D4AF37;">🤖 Personalized AI Insights</h4>
            <p style="color: rgba(255, 255, 255, 0.8); font-size: 0.9em;">Get recommendations tailored to your interests, budget, and travel style</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div style="text-align: center; padding: 20px; background: rgba(26, 26, 46, 0.4); border-radius: 10px; border: 1px solid rgba(212, 175, 55, 0.2); margin-bottom: 20px;">
            <h4 style="color: #D4AF37;">⚡ Real-Time Updates</h4>
            <p style="color: rgba(255, 255, 255, 0.8); font-size: 0.9em;">Stay informed with current information about attractions, events, and services</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div style="text-align: center; padding: 20px; background: rgba(26, 26, 46, 0.4); border-radius: 10px; border: 1px solid rgba(212, 175, 55, 0.2); margin-bottom: 20px;">
            <h4 style="color: #D4AF37;">🔄 Seamless Integration</h4>
            <p style="color: rgba(255, 255, 255, 0.8); font-size: 0.9em;">Easily access Dubai's attractions, restaurants, and transport options</p>
        </div>
        """, unsafe_allow_html=True)
    
    # Sustainable Travel Tips Section
    st.markdown("""
    <h2 style="text-align: center; margin: 50px 0 30px 0;">
        <span style="background: linear-gradient(135deg, #D4AF37, #f4e5b2); -webkit-background-clip: text; -webkit-text-fill-color: transparent; background-clip: text;">
            🌱 Travel Sustainably in Dubai
        </span>
    </h2>
    """, unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown("""
        <div style="padding: 25px; background: rgba(26, 46, 26, 0.7); border-radius: 10px; border: 2px solid rgba(144, 238, 144, 0.5); margin-bottom: 20px;">
            <h4 style="color: #A8F5A8; font-weight: bold;">🚇 Eco-Friendly Transport</h4>
            <p style="color: #FFFFFF;">Use Dubai Metro, trams, and electric buses to reduce your carbon footprint while exploring the city</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div style="padding: 25px; background: rgba(26, 46, 26, 0.7); border-radius: 10px; border: 2px solid rgba(144, 238, 144, 0.5); margin-bottom: 20px;">
            <h4 style="color: #A8F5A8; font-weight: bold;">♻️ Responsible Tourism</h4>
            <p style="color: #FFFFFF;">Support local businesses, respect cultural sites, and follow Dubai's environmental initiatives</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div style="padding: 25px; background: rgba(26, 46, 26, 0.7); border-radius: 10px; border: 2px solid rgba(144, 238, 144, 0.5); margin-bottom: 20px;">
            <h4 style="color: #A8F5A8; font-weight: bold;">💧 Water Conservation</h4>
            <p style="color: #FFFFFF;">Choose eco-certified hotels and attractions that prioritize water conservation and sustainability</p>
        </div>
        """, unsafe_allow_html=True)
    
    # Blog Section
    st.markdown("""
    <h2 style="text-align: center; margin: 50px 0 30px 0;">
        <span style="background: linear-gradient(135deg, #D4AF37, #f4e5b2); -webkit-background-clip: text; -webkit-text-fill-color: transparent; background-clip: text;">
            📝 Dubai Travel Blog
        </span>
    </h2>
    """, unsafe_allow_html=True)
    
    with st.expander("📍 Top 10 Dubai Attractions You Can't Miss", expanded=False):
        st.markdown("""
        Discover the must-see spots in Dubai:
        
        1. **Burj Khalifa** - The world's tallest building with breathtaking observation decks
        2. **Dubai Mall** - Shop till you drop at one of the world's largest shopping centers
        3. **Palm Jumeirah** - Marvel at this man-made island shaped like a palm tree
        4. **Dubai Marina** - Experience luxury waterfront living and dining
        5. **Burj Al Arab** - Admire Dubai's iconic sail-shaped hotel
        6. **Dubai Frame** - See old and new Dubai from this stunning golden frame
        7. **Gold Souk** - Browse traditional markets filled with gold jewelry
        8. **La Mer Beach** - Relax at Dubai's trendy beachfront destination
        9. **Dubai Miracle Garden** - Wander through millions of blooming flowers
        10. **Dubai Fountain** - Watch the world's largest choreographed fountain show
        
        💡 *Pro tip: Book tickets online for attractions to save time and money!*
        """)
    
    with st.expander("🌱 Sustainable Travel Guide for UAE", expanded=False):
        st.markdown("""
        Make your Dubai trip eco-friendly:
        
        **Green Transportation:**
        - Use the Dubai Metro - efficient, air-conditioned, and eco-friendly
        - Rent electric scooters or bikes for short distances
        - Choose ride-sharing apps for carpooling options
        
        **Eco-Friendly Accommodations:**
        - Stay at LEED-certified green hotels like Jumeirah Emirates Towers
        - Look for hotels with solar panels and water recycling systems
        - Support accommodations that minimize single-use plastics
        
        **Responsible Tourism:**
        - Respect local culture and dress modestly at religious sites
        - Support local businesses and artisans at traditional souks
        - Participate in beach clean-up activities organized by community groups
        - Avoid wildlife tourism that exploits animals
        
        🌍 *Dubai aims to reduce carbon emissions by 30% by 2030. Be part of the solution!*
        """)
    
    with st.expander("💰 Budget Travel Tips for Dubai", expanded=False):
        st.markdown("""
        Enjoy luxury on a budget:
        
        **Free Attractions:**
        - Dubai Fountain shows (daily at Dubai Mall)
        - Jumeirah Beach public access
        - Dubai Creek waterfront walk
        - Al Fahidi Historical District exploration
        
        **Money-Saving Hacks:**
        - Visit during shoulder season (April-May, Sept-Oct) for cheaper hotels
        - Use the Nol Card for discounted metro and bus fares
        - Eat at local cafeterias instead of hotel restaurants
        - Shop during Dubai Shopping Festival for massive discounts
        - Book city tours through GetYourGuide for better deals
        
        **Budget Accommodation:**
        - Stay in Deira or Bur Dubai for affordable hotels
        - Book hostels with pools and social areas
        - Consider Airbnb apartments for longer stays
        
        💸 *Average daily budget: $50-80 for budget travelers, $150-250 for mid-range*
        """)
    
    # More blogs button
    if 'show_more_blogs' not in st.session_state:
        st.session_state.show_more_blogs = False
    
    col1, col2, col3 = st.columns([1,1,1])
    with col2:
        if st.button("📚 More Dubai Blogs", width="stretch"):
            st.session_state.show_more_blogs = not st.session_state.show_more_blogs
    
    if st.session_state.show_more_blogs:
        col1, col2 = st.columns(2)
        with col1:
            st.markdown("""
            <div style="background: rgba(26, 26, 46, 0.5); padding: 15px; border-radius: 8px; border: 1px solid rgba(212, 175, 55, 0.3); margin: 10px 0;">
                <h4 style="color: #D4AF37;">👨‍👩‍👧‍👦 Family Trips in Dubai</h4>
                <p style="color: rgba(255, 255, 255, 0.8); font-size: 0.9em;">Kid-friendly attractions, theme parks, and family dining options</p>
            </div>
            """, unsafe_allow_html=True)
        
        with col2:
            st.markdown("""
            <div style="background: rgba(26, 26, 46, 0.5); padding: 15px; border-radius: 8px; border: 1px solid rgba(212, 175, 55, 0.3); margin: 10px 0;">
                <h4 style="color: #D4AF37;">🌃 Dubai Nightlife Guide</h4>
                <p style="color: rgba(255, 255, 255, 0.8); font-size: 0.9em;">Best rooftop bars, clubs, and evening entertainment</p>
            </div>
            """, unsafe_allow_html=True)
        
        col1, col2 = st.columns(2)
        with col1:
            st.markdown("""
            <div style="background: rgba(26, 26, 46, 0.5); padding: 15px; border-radius: 8px; border: 1px solid rgba(212, 175, 55, 0.3); margin: 10px 0;">
                <h4 style="color: #D4AF37;">🕌 Cultural Etiquette in UAE</h4>
                <p style="color: rgba(255, 255, 255, 0.8); font-size: 0.9em;">Essential cultural norms, dress codes, and local customs</p>
            </div>
            """, unsafe_allow_html=True)
        
        with col2:
            st.markdown("""
            <div style="background: rgba(26, 26, 46, 0.5); padding: 15px; border-radius: 8px; border: 1px solid rgba(212, 175, 55, 0.3); margin: 10px 0;">
                <h4 style="color: #D4AF37;">🍽️ Foodie's Guide to Dubai</h4>
                <p style="color: rgba(255, 255, 255, 0.8); font-size: 0.9em;">Best restaurants, street food, and local cuisine experiences</p>
            </div>
            """, unsafe_allow_html=True)
    
    st.markdown("""
    <h2 style="text-align: center; margin: 50px 0 30px 0;">
        <span style="background: linear-gradient(135deg, #D4AF37, #f4e5b2); -webkit-background-clip: text; -webkit-text-fill-color: transparent; background-clip: text;">
            💰 Pricing Plans
        </span>
    </h2>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div style="background: rgba(26, 26, 46, 0.6); padding: 25px; border-radius: 10px; border: 2px solid #D4AF37;">
            <h3 style="color: #D4AF37; margin-bottom: 15px;">Free Plan includes:</h3>
            <ul style="color: rgba(255, 255, 255, 0.8); line-height: 1.8; list-style-type: none; padding-left: 0;">
                <li>✅ Unlimited Dubai information queries</li>
                <li>✅ Location-based recommendations</li>
                <li>✅ Dining, shopping & attraction guidance</li>
                <li>✅ Cultural insights and tips</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div style="background: rgba(26, 26, 46, 0.8); padding: 25px; border-radius: 10px; border: 2px solid #D4AF37; box-shadow: 0 4px 15px rgba(212, 175, 55, 0.2);">
            <h3 style="background: linear-gradient(135deg, #D4AF37, #f4e5b2); -webkit-background-clip: text; -webkit-text-fill-color: transparent; background-clip: text; margin-bottom: 15px; font-size: 1.1em;">Premium Trip Planning ($9.99 for 30 days - No Auto-Renewal, Pay as Needed After):</h3>
            <ul style="color: rgba(255, 255, 255, 0.9); line-height: 1.8; list-style-type: none; padding-left: 0;">
                <li>🌟 Personalized trip itineraries</li>
                <li>📅 Day-by-day planning</li>
                <li>💰 Budget optimization</li>
                <li>🎯 Interactive customization</li>
                <li>✅ Simple pay-per-use after 30 days</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    
    # CTA Button
    st.markdown("<br>", unsafe_allow_html=True)
    col1, col2, col3 = st.columns([1,2,1])
    with col2:
        if st.button("🚀 Start Exploring Dubai", type="primary", width="stretch"):
            st.query_params.update(page="app")
            st.rerun()
    
    st.markdown("<br><br>", unsafe_allow_html=True)
    st.markdown("---")
    st.markdown("""
    <div style="text-align: center; padding: 20px;">
        <p style="color: #D4AF37; font-weight: bold; font-size: 1.1em;">Trusted by tourists, residents, and nationals</p>
        <p style="color: rgba(255, 255, 255, 0.7);">Your personal guide to the best of Dubai | Powered by AI | Available 24/7</p>
    </div>
    """, unsafe_allow_html=True)

# Check if we should show landing page
page_param = st.query_params.get("page", None)
if page_param != "app":
    show_landing_page()
    st.stop()

# Add "Home" button for returning to landing page (since browser back doesn't work reliably with Streamlit)
with st.sidebar:
    st.markdown("---")
    if st.button("🏠 Back to Home", width="stretch"):
        st.query_params.clear()
        st.rerun()

# Initialize services
@st.cache_resource
def get_dubai_agent():
    return DubaiAgent()

@st.cache_resource
def get_location_service():
    return LocationService()

@st.cache_resource  
def get_trip_planner():
    return TripPlanner()

def add_hotel_affiliate_link(response, user_query, message_id=None):
    """Add affiliate link for hotel-related queries - only once per response"""
    query_hash = str(hash(user_query))[:8]
    print(f"DEBUG-AFFILIATE: ENTRY for query hash {query_hash}: '{user_query[:50]}...'", flush=True)
    
    # Check if affiliates are enabled - accept multiple truthy values
    enable_affiliates_raw = os.environ.get("ENABLE_AFFILIATES", "false")
    enable_affiliates = enable_affiliates_raw.lower() in {"true", "1", "yes", "on"}
    print(f"DEBUG-AFFILIATE: ENABLE_AFFILIATES='{enable_affiliates_raw}' -> {enable_affiliates}", flush=True)
    
    if not enable_affiliates:
        print(f"DEBUG-AFFILIATE: Affiliates disabled, skipping for query hash {query_hash}", flush=True)
        return response
    
    # Get affiliate URL and validate it's properly configured
    hotels_affiliate_url = os.environ.get("HOTELS_AFFILIATE_URL", "").strip()
    url_configured = bool(hotels_affiliate_url and hotels_affiliate_url.startswith("http"))
    print(f"DEBUG-AFFILIATE: URL configured: {url_configured}", flush=True)
    
    if not url_configured:
        print(f"DEBUG-AFFILIATE: No valid affiliate URL configured, skipping for query hash {query_hash}", flush=True)
        return response
    
    # Check if response already contains the actual affiliate URL to avoid duplication
    if hotels_affiliate_url in response:
        print(f"DEBUG-AFFILIATE: Affiliate URL already present in response, skipping for query hash {query_hash}", flush=True)
        return response
    
    # Hotel intent detection - case insensitive regex
    hotel_pattern = r'\b(hotel|hotels|accommodation|stay|where to stay|book a hotel)\b'
    intent_detected = bool(re.search(hotel_pattern, user_query, re.IGNORECASE))
    print(f"DEBUG-AFFILIATE: Hotel intent detected: {intent_detected} for query hash {query_hash}", flush=True)
    
    if intent_detected:
        # Append affiliate link with proper formatting
        affiliate_cta = f"\n\n🏨 Need a place to stay? [See Dubai hotel deals on Hotels.com]({hotels_affiliate_url})\n*Your booking supports our Dubai Visitor AI Agent, at no cost to you.*"
        response += affiliate_cta
        print(f"DEBUG-AFFILIATE: Added affiliate link to response for query hash {query_hash}", flush=True)
    
    return response

def detect_package_intent(user_query):
    """Detect if user query is related to travel packages"""
    query_lower = user_query.lower()
    
    # Package keywords
    package_keywords = [
        "package", "travel package", "vacation package", "holiday package", 
        "bundle", "bundle deal", "itinerary package", "vacation deal", 
        "package deal", "all-in-one trip", "package holidays", "package tours"
    ]
    
    # Package phrases
    package_phrases = [
        "plan a package", "book a package", "travel packages for", 
        "package to dubai", "family package", "multi-day package", 
        "itinerary package", "full trip package"
    ]
    
    # Check keywords
    for keyword in package_keywords:
        if keyword in query_lower:
            return True
    
    # Check phrases
    for phrase in package_phrases:
        if phrase in query_lower:
            return True
    
    return False

def should_send_cheaptickets_cta(user_query, session_messages):
    """Determine if CheapTickets CTA should be sent based on intent and rate limiting"""
    import os
    import time
    
    # Check if affiliates are enabled
    enable_affiliates_raw = os.environ.get("ENABLE_AFFILIATES", "false")
    enable_affiliates = enable_affiliates_raw.lower() in {"true", "1", "yes", "on"}
    
    if not enable_affiliates:
        return False
    
    # Check if CHEAPTICKETS_AFFILIATE_URL is configured
    cheaptickets_url = os.environ.get("CHEAPTICKETS_AFFILIATE_URL", "").strip()
    if not cheaptickets_url or not cheaptickets_url.startswith("http"):
        return False
    
    # Check package intent
    if not detect_package_intent(user_query):
        return False
    
    # Rate limiting: max 3 CTAs per hour per session
    current_time = time.time()
    one_hour_ago = current_time - 3600
    
    # Count CheapTickets CTAs sent in the last hour
    cta_count = 0
    for message in session_messages:
        if (message.get("role") == "assistant" and 
            message.get("content", "").find("CheapTickets") != -1 and
            message.get("timestamp", 0) > one_hour_ago):
            cta_count += 1
    
    if cta_count >= 3:
        return False
    
    # Check for duplication in recent messages
    cheaptickets_url = os.environ.get("CHEAPTICKETS_AFFILIATE_URL", "")
    for message in session_messages[-5:]:  # Check last 5 messages
        if cheaptickets_url in message.get("content", ""):
            return False
    
    return True

def create_cheaptickets_cta_message():
    """Create the CheapTickets CTA message"""
    import os
    import time
    
    cheaptickets_url = os.environ.get("CHEAPTICKETS_AFFILIATE_URL", "")
    
    cta_content = f"""✈️ Looking for travel packages or all-in-one deals?
Explore curated travel packages on CheapTickets:
[Explore Travel Packages on CheapTickets]({cheaptickets_url})
*Your booking supports our Dubai AI Visitor Agent, at no cost to you.*"""
    
    return {
        "role": "assistant",
        "content": cta_content,
        "timestamp": time.time()
    }

def add_orbitz_affiliate_link(response, user_query, message_id=None):
    """Add Orbitz affiliate link for travel package related queries"""
    query_hash = str(hash(user_query))[:8]
    print(f"DEBUG-ORBITZ-AFFILIATE: ENTRY for query hash {query_hash}: '{user_query[:50]}...'", flush=True)
    
    # Check if affiliates are enabled
    enable_affiliates_raw = os.environ.get("ENABLE_AFFILIATES", "false")
    enable_affiliates = enable_affiliates_raw.lower() in {"true", "1", "yes", "on"}
    print(f"DEBUG-ORBITZ-AFFILIATE: ENABLE_AFFILIATES='{enable_affiliates_raw}' -> {enable_affiliates}", flush=True)
    
    if not enable_affiliates:
        print(f"DEBUG-ORBITZ-AFFILIATE: Affiliates disabled, skipping for query hash {query_hash}", flush=True)
        return response
    
    # Orbitz affiliate URL
    orbitz_url = "https://www.anrdoezrs.net/click-101545352-12839417"
    
    # Check if response already contains the affiliate URL to avoid duplication
    if orbitz_url in response:
        print(f"DEBUG-ORBITZ-AFFILIATE: Affiliate URL already present in response, skipping for query hash {query_hash}", flush=True)
        return response
    
    # Travel package intent detection - case insensitive regex
    package_pattern = r'\b(travel package|vacation package|holiday package|package deal|travel deal|bundle|all-in-one|complete package|trip package|travel bundle|vacation bundle)\b'
    intent_detected = bool(re.search(package_pattern, user_query, re.IGNORECASE))
    print(f"DEBUG-ORBITZ-AFFILIATE: Package intent detected: {intent_detected} for query hash {query_hash}", flush=True)
    
    if intent_detected:
        # Append affiliate link with proper formatting
        affiliate_cta = f"\n\n🗺️ **Complete travel packages with flights + hotels:**\n[Book Dubai Travel on Orbitz]({orbitz_url})\n*Your booking supports our Dubai Visitor AI Agent, at no cost to you.*"
        response += affiliate_cta
        print(f"DEBUG-ORBITZ-AFFILIATE: Added affiliate link to response for query hash {query_hash}", flush=True)
    
    return response

def add_luxury_hotel_affiliate_link(response, user_query, message_id=None):
    """Add luxury hotel affiliate link for luxury hotel-related queries"""
    query_hash = str(hash(user_query))[:8]
    print(f"DEBUG-LUXURY-AFFILIATE: ENTRY for query hash {query_hash}: '{user_query[:50]}...'", flush=True)
    
    # Check if affiliates are enabled
    enable_affiliates_raw = os.environ.get("ENABLE_AFFILIATES", "false")
    enable_affiliates = enable_affiliates_raw.lower() in {"true", "1", "yes", "on"}
    print(f"DEBUG-LUXURY-AFFILIATE: ENABLE_AFFILIATES='{enable_affiliates_raw}' -> {enable_affiliates}", flush=True)
    
    if not enable_affiliates:
        print(f"DEBUG-LUXURY-AFFILIATE: Affiliates disabled, skipping for query hash {query_hash}", flush=True)
        return response
    
    # Palazzo Versace Dubai Hotel affiliate URL
    luxury_hotel_url = "https://xmknb.com/g/6z621dqopy52cfc8907e080b20079f/"
    
    # Check if response already contains affiliate URL to avoid duplication
    if luxury_hotel_url in response:
        print(f"DEBUG-LUXURY-AFFILIATE: Luxury hotel URL already present in response, skipping for query hash {query_hash}", flush=True)
        return response
    
    # Luxury hotel intent detection - case insensitive regex
    luxury_pattern = r'\b(luxury hotel|luxury hotels|luxury accommodation|5 star hotel|palazzo versace|versace hotel|high end hotel|premium hotel|luxury resort|upscale hotel|deluxe hotel|luxury stay)\b'
    intent_detected = bool(re.search(luxury_pattern, user_query, re.IGNORECASE))
    print(f"DEBUG-LUXURY-AFFILIATE: Luxury hotel intent detected: {intent_detected} for query hash {query_hash}", flush=True)
    
    if intent_detected:
        # Append luxury hotel affiliate link with proper formatting
        affiliate_cta = f"\n\n💎 **Experience Dubai luxury at its finest:**\n[Book Palazzo Versace Dubai Hotel - Ultra-luxury resort]({luxury_hotel_url})\n*Your booking supports our Dubai Visitor AI Agent, at no cost to you.*"
        response += affiliate_cta
        print(f"DEBUG-LUXURY-AFFILIATE: Added luxury hotel affiliate link to response for query hash {query_hash}", flush=True)
    
    return response

def add_flight_affiliate_link(response, user_query, message_id=None):
    """Add flight affiliate link (Flight Network) for flight-related queries"""
    query_hash = str(hash(user_query))[:8]
    print(f"DEBUG-FLIGHT-AFFILIATE: ENTRY for query hash {query_hash}: '{user_query[:50]}...'", flush=True)
    
    # Check if affiliates are enabled
    enable_affiliates_raw = os.environ.get("ENABLE_AFFILIATES", "false")
    enable_affiliates = enable_affiliates_raw.lower() in {"true", "1", "yes", "on"}
    print(f"DEBUG-FLIGHT-AFFILIATE: ENABLE_AFFILIATES='{enable_affiliates_raw}' -> {enable_affiliates}", flush=True)
    
    if not enable_affiliates:
        print(f"DEBUG-FLIGHT-AFFILIATE: Affiliates disabled, skipping for query hash {query_hash}", flush=True)
        return response
    
    # Flight affiliate URL (removed Gotogate)
    flight_network_url = "https://www.kqzyfj.com/click-101545352-17112385"
    
    # Check if response already contains affiliate URL to avoid duplication
    if flight_network_url in response:
        print(f"DEBUG-FLIGHT-AFFILIATE: Flight affiliate URL already present in response, skipping for query hash {query_hash}", flush=True)
        return response
    
    # Flight intent detection - case insensitive regex
    flight_pattern = r'\b(flights?|plane tickets?|airfare|book a flight|cheap flights?|travel to dubai|airline tickets?|fly to dubai|ticket prices?|booking flights?|travel|tavel|travell)\b'
    intent_detected = bool(re.search(flight_pattern, user_query, re.IGNORECASE))
    print(f"DEBUG-FLIGHT-AFFILIATE: Flight intent detected: {intent_detected} for query hash {query_hash}", flush=True)
    
    if intent_detected:
        # Append flight affiliate link with proper formatting (removed Gotogate)
        affiliate_cta = f"\n\n✈️ **Find the best flight deals:**\n[Save up to 60% on flights]({flight_network_url})\n*Your booking supports our Dubai Visitor AI Agent, at no cost to you.*"
        response += affiliate_cta
        print(f"DEBUG-FLIGHT-AFFILIATE: Added flight affiliate link to response for query hash {query_hash}", flush=True)
    
    return response

def display_long_response(content, max_chunk_size=100):
    """BULLETPROOF single-display solution for custom domain compatibility"""
    print(f"DEBUG: BULLETPROOF-SINGLE - Input response length: {len(content)} characters")
    print(f"DEBUG: BULLETPROOF-SINGLE - Response preview: '{content[:100]}...'")
    print(f"DEBUG: BULLETPROOF-SINGLE - Response ending: '...{content[-100:]}'")
    
    # CRITICAL FIX: Always use single st.markdown() call to prevent content loss
    # Custom domain appears to have issues with multiple consecutive st.write() calls
    print(f"DEBUG: BULLETPROOF-SINGLE - Using single st.markdown() for entire response")
    
    try:
        # Use st.markdown with unsafe_allow_html=False for safety
        st.markdown(content)
        print(f"DEBUG: BULLETPROOF-SINGLE - Successfully displayed entire {len(content)} character response")
    except Exception as e:
        # Fallback: if single display fails, show error
        print(f"DEBUG: BULLETPROOF-SINGLE - Single display failed: {str(e)}")
        error_msg = f"Response display error. Content length: {len(content)} characters. Please refresh and try again."
        st.error(error_msg)
    
    print(f"DEBUG: BULLETPROOF-SINGLE - COMPLETED single display operation")


# Initialize session state
if 'messages' not in st.session_state:
    st.session_state.messages = []
    # Add welcome message
    welcome_msg = {
        "role": "assistant",
        "content": "🗺️ Plan Your Dubai Trip with AI\n\nFrom must-see attractions to hotel deals, transport tips, and hidden gems – our Dubai AI Agent gives you instant, reliable, and clear answers.\n💡 Just type your question below to ask me anything about Dubai and start planning your perfect trip stress-free."
    }
    st.session_state.messages.append(welcome_msg)

if 'user_location' not in st.session_state:
    st.session_state.user_location = None

if 'location_context' not in st.session_state:
    st.session_state.location_context = ""

if 'affiliate_added_messages' not in st.session_state:
    st.session_state.affiliate_added_messages = set()

# Startup environment logging (only once)
if 'startup_logged' not in st.session_state:
    enable_affiliates_raw = os.environ.get("ENABLE_AFFILIATES", "NOT_SET")
    hotels_url_exists = bool(os.environ.get("HOTELS_AFFILIATE_URL", "").strip())
    print(f"DEBUG-STARTUP: ENABLE_AFFILIATES='{enable_affiliates_raw}', HOTELS_URL_EXISTS={hotels_url_exists}", flush=True)
    st.session_state.startup_logged = True


# Apply gold & black theme to main app
st.markdown("""
<style>
    /* Remove gaps at top of app page - hide Streamlit header */
    header[data-testid="stHeader"] {
        display: none !important;
    }
    
    .main .block-container {
        padding-top: 0rem !important;
        padding-bottom: 1rem !important;
        max-width: 100% !important;
    }
    
    section[data-testid="stSidebar"] > div {
        padding-top: 1rem !important;
    }
    
    /* Main app styling - Gold & Black theme */
    .main {
        background-color: #0a0a0a;
    }
    
    /* Header styling */
    .app-header h1 {
        background: linear-gradient(135deg, #D4AF37, #f4e5b2);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        font-size: 2.5em;
        font-weight: 700;
        margin-bottom: 5px;
    }
    
    .app-subtitle {
        color: rgba(255, 255, 255, 0.7);
        font-size: 1.1em;
        font-style: italic;
    }
    
    /* Tab styling */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        background-color: rgba(26, 26, 46, 0.5);
        padding: 10px;
        border-radius: 10px;
    }
    
    .stTabs [data-baseweb="tab"] {
        background-color: rgba(26, 26, 46, 0.8);
        color: rgba(255, 255, 255, 0.7);
        border: 1px solid rgba(212, 175, 55, 0.2);
        border-radius: 8px;
        padding: 10px 20px;
        font-weight: 500;
    }
    
    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, rgba(212, 175, 55, 0.2), rgba(212, 175, 55, 0.1));
        border-color: #D4AF37;
        color: #D4AF37;
    }
    
    /* Sidebar styling */
    [data-testid="stSidebar"] {
        background-color: #1a1a2e;
    }
    
    /* Chat message styling */
    .stChatMessage {
        background-color: rgba(26, 26, 46, 0.6);
        border: 1px solid rgba(212, 175, 55, 0.1);
        border-radius: 10px;
    }
    
    /* Input styling */
    .stTextInput > div > div > input {
        background-color: rgba(26, 26, 46, 0.8);
        color: white;
        border: 1px solid rgba(212, 175, 55, 0.3);
    }
    
    .stTextInput > div > div > input:focus {
        border-color: #D4AF37;
        box-shadow: 0 0 0 1px #D4AF37;
    }
    
    /* Button styling in app */
    .stButton > button:not([kind="primary"]) {
        background-color: rgba(26, 26, 46, 0.8);
        color: #D4AF37;
        border: 1px solid #D4AF37;
    }
    
    .stButton > button:not([kind="primary"]):hover {
        background-color: rgba(212, 175, 55, 0.1);
        border-color: #f4e5b2;
    }
    
    /* Compact footer styling */
    .legal-footer {
        font-size: 0.85em !important;
        padding: 10px 0 !important;
        margin-top: 20px !important;
    }
    
    .legal-footer a {
        color: #D4AF37 !important;
        text-decoration: none !important;
        margin: 0 10px !important;
        font-size: 0.9em !important;
    }
    
    .legal-footer a:hover {
        color: #f4e5b2 !important;
        text-decoration: underline !important;
    }
    
    /* Override Streamlit button colors in footer - ULTIMATE SPECIFICITY */
    button[data-testid="stBaseButton-secondary"] {
        color: #D4AF37 !important;
        border-color: transparent !important;
        background-color: transparent !important;
    }
    
    button[data-testid="stBaseButton-secondary"]:hover {
        color: #f4e5b2 !important;
        background-color: rgba(212, 175, 55, 0.1) !important;
    }
    
    button[data-testid="stBaseButton-secondary"] p {
        color: #D4AF37 !important;
    }
    
    button[data-testid="stBaseButton-secondary"]:hover p {
        color: #f4e5b2 !important;
    }
    
    /* Sticky chat input at bottom */
    .stChatInput {
        position: fixed !important;
        bottom: 0 !important;
        left: 0 !important;
        right: 0 !important;
        background-color: #0a0a0a !important;
        padding: 15px 20px !important;
        border-top: 2px solid #D4AF37 !important;
        z-index: 1000 !important;
        margin: 0 !important;
    }
    
    /* Add padding to bottom of chat messages to prevent overlap with sticky input */
    .stChatMessage {
        margin-bottom: 10px !important;
    }
    
    /* Add bottom padding to main container to account for sticky input */
    .main .block-container {
        padding-bottom: 100px !important;
    }
</style>
""", unsafe_allow_html=True)

# Header
st.markdown("""
<div class="app-header">
    <h1>✨ Dubai Visitor AI Agent – Your Smart Travel Guide to Dubai</h1>
    <p class="app-subtitle">Your AI-powered assistant for hotels, flights, attractions, and everything Dubai!</p>
</div>
""", unsafe_allow_html=True)

# Handle payment callbacks first
if handle_payment_callbacks():
    st.stop()

# Navigation tabs - add Trip Planning tab
current_user = get_current_user()

if current_user:
    # Show subscription badge
    subscription_badge = get_subscription_badge(current_user['user_id'])
    
    # Create tabs based on user status
    if is_user_premium(current_user['user_id']):
        tab1, tab2, tab3, tab4 = st.tabs([
            "💬 Chat Assistant", 
            "🗓️ Trip Planning", 
            "🗺️ Interactive Map",
            "⚙️ Account"
        ])
    else:
        tab1, tab2, tab3, tab4 = st.tabs([
            "💬 Chat Assistant", 
            "🌟 Get Premium",
            "🗺️ Interactive Map", 
            "⚙️ Account"
        ])
else:
    tab1, tab2, tab3, tab4 = st.tabs(["💬 Chat Assistant", "👤 Login", "📝 Create Account", "🗺️ Interactive Map"])

# Chat Assistant Tab
with tab1:
    # Main chat interface
    # Sidebar for helpful links (account/login removed per user feedback)
    with st.sidebar:
        st.header("✈️ Helpful Dubai Travel Links")
        
        # Check if affiliates are enabled
        enable_affiliates_raw = os.environ.get("ENABLE_AFFILIATES", "false")
        enable_affiliates = enable_affiliates_raw.lower() in {"true", "1", "yes", "on"}
        
        if enable_affiliates:
            # Hotels section
            hotels_affiliate_url = os.environ.get("HOTELS_AFFILIATE_URL", "").strip()
            if hotels_affiliate_url and hotels_affiliate_url.startswith("http"):
                st.markdown("**🏨 Dubai Hotels – Compare & Book**")
                st.markdown("Find the best Dubai hotels for every budget, from luxury resorts on Palm Jumeirah to affordable city stays.")
                st.markdown(f"👉 [Find Dubai Hotels on Hotels.com]({hotels_affiliate_url})")
                st.markdown("")
            
            # Dubai Luxury Hotels section
            luxury_hotel_url = "https://xmknb.com/g/6z621dqopy52cfc8907e080b20079f/"
            st.markdown("**💎 Dubai Luxury Hotels – Ultra-Premium Experience**")
            st.markdown("Experience the ultimate in luxury accommodation at Dubai's most exclusive hotels and resorts.")
            st.markdown(f"👉 [Book Palazzo Versace Dubai Hotel]({luxury_hotel_url})")
            st.markdown("")
            
            # Travel Packages section
            cheaptickets_affiliate_url = os.environ.get("CHEAPTICKETS_AFFILIATE_URL", "").strip()
            orbitz_affiliate_url = "https://www.anrdoezrs.net/click-101545352-12839417"
            st.markdown("**🌍 Dubai Travel Packages – Flights + Hotels**")
            st.markdown("Save money with all-in-one Dubai vacation packages that include flights and hotels. Perfect for families and couples.")
            if cheaptickets_affiliate_url and cheaptickets_affiliate_url.startswith("http"):
                st.markdown(f"👉 [Explore Travel Packages on CheapTickets]({cheaptickets_affiliate_url})")
            st.markdown(f"👉 [Book Dubai Travel on Orbitz]({orbitz_affiliate_url})")
            st.markdown("")
            
            # Flights section
            flight_network_url = "https://www.kqzyfj.com/click-101545352-17112385"
            st.markdown("**🛫 Cheap Flights to Dubai**")
            st.markdown("Search and compare cheap flights to Dubai from top international airlines.")
            st.markdown(f"👉 [Find Flights to Dubai]({flight_network_url})")
            st.markdown("")
            
            # Attractions & Tours section
            st.markdown("**🎢 Dubai Attractions & Tours**")
            st.markdown("Book tickets for Burj Khalifa, Dubai Frame, theme parks, desert safaris, and more with trusted partners.")
            st.markdown("👉 Explore Dubai Tours & Tickets")
            st.markdown("")
            
            # Transport & Car Rentals section
            st.markdown("**🚖 Transport & Car Rentals in Dubai**")
            st.markdown("Get the best deals on car rentals, airport transfers, and taxis to move around Dubai easily.")
            st.markdown("👉 Book Car Rentals in Dubai")
            st.markdown("")
            
            # Consolidated disclosure
            st.caption("*Booking supports our Dubai Visitor AI Agent, at no cost to you.*")
            st.markdown("---")
                
        else:
            st.info("Affiliate recommendations are currently disabled.")
            st.markdown("---")
        
        # Quick action buttons (keeping these as they're useful for users)
        st.markdown("**🚀 Quick Actions:**")
        
        if st.button("🍽️ Find Restaurants"):
            query = "Show me restaurants in Dubai"
            st.session_state.messages.append({"role": "user", "content": query})
            st.session_state.quick_action_query = query
            st.rerun()
        
        if st.button("🛍️ Shopping Areas"):
            query = "Where can I go shopping in Dubai?"
            st.session_state.messages.append({"role": "user", "content": query})
            st.session_state.quick_action_query = query
            st.rerun()
        
        if st.button("🎯 Top Attractions"):
            query = "What are the must-see attractions in Dubai?"
            st.session_state.messages.append({"role": "user", "content": query})
            st.session_state.quick_action_query = query
            st.rerun()
        
        if st.button("🚇 Transport Info"):
            query = "How do I get around Dubai?"
            st.session_state.messages.append({"role": "user", "content": query})
            st.session_state.quick_action_query = query
            st.rerun()
        
        # New chat button
        st.markdown("---")
        if st.button("🆕 New Chat", type="secondary", width="stretch"):
            st.session_state.messages = [st.session_state.messages[0]]  # Keep welcome message
            st.success("Started new chat! 💬")
            st.rerun()

    # Process quick action query if set
    if hasattr(st.session_state, 'quick_action_query') and st.session_state.quick_action_query:
        query = st.session_state.quick_action_query
        st.session_state.quick_action_query = None  # Clear the flag
        
        # Generate AI response for quick action
        with st.spinner("Thinking..."):
            try:
                dubai_agent = get_dubai_agent()
                context = {
                    "user_location": st.session_state.user_location,
                    "location_context": st.session_state.location_context,
                    "chat_history": st.session_state.messages[-3:]
                }
                response = dubai_agent.get_response(query, context)
                
                # Add affiliate links if applicable
                response = add_hotel_affiliate_link(response, query)
                response = add_luxury_hotel_affiliate_link(response, query)
                response = add_orbitz_affiliate_link(response, query)
                response = add_flight_affiliate_link(response, query)
                
                # Debug logging for response length
                response_length = len(response) if response else 0
                print(f"DEBUG: Quick Action Response length: {response_length} characters")
                
                # Add main response to session state
                st.session_state.messages.append({"role": "assistant", "content": response})
                
                # Check if we should send CheapTickets CTA as separate message for quick actions
                if should_send_cheaptickets_cta(query, st.session_state.messages):
                    cta_message = create_cheaptickets_cta_message()
                    st.session_state.messages.append(cta_message)
                    print(f"DEBUG-CHEAPTICKETS: Added CTA message for quick action package query")
                
                st.rerun()
            except Exception as e:
                error_message = "I apologize, but I'm having trouble processing your request right now. Please try again in a moment."
                st.session_state.messages.append({"role": "assistant", "content": error_message})
                st.rerun()

    # Interactive Dubai Map
    with st.expander("🗺️ Interactive Dubai Map", expanded=False):
        st.markdown("""
        <div style="border: 2px solid #D4AF37; border-radius: 10px; overflow: hidden; box-shadow: 0 4px 15px rgba(212, 175, 55, 0.3);">
            <iframe 
                src="https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d462560.6828077403!2d54.94755911345196!3d25.075759405639312!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x3e5f43496ad9c645%3A0xbde66e502429251!2sDubai!5e0!3m2!1sen!2sae!4v1728050000000!5m2!1sen!2sae" 
                width="100%" 
                height="450" 
                style="border:0;" 
                allowfullscreen="" 
                loading="lazy" 
                referrerpolicy="no-referrer-when-downgrade"
                title="Interactive map of Dubai showing major attractions and areas">
            </iframe>
        </div>
        <p style="text-align: center; color: rgba(255, 255, 255, 0.6); margin-top: 10px; font-size: 0.9em;">
            Explore Dubai's locations - Click and drag to navigate, scroll to zoom
        </p>
        """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Display chat history
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            content = message["content"]
            # Use unified display function for all messages
            if message["role"] == "assistant":
                display_long_response(content)
            else:
                st.markdown(content)

    # Chat input at bottom
    if prompt := st.chat_input("Ask me anything about Dubai..."):
        # Add location context if available
        full_prompt = prompt
        if st.session_state.location_context and "near" not in prompt.lower():
            full_prompt += f" {st.session_state.location_context}"
        
        # Add user message to chat history immediately
        st.session_state.messages.append({"role": "user", "content": prompt})
        
        # Get AI response with thinking placeholder - NO IMMEDIATE DISPLAY
        with st.spinner("Thinking..."):
            try:
                dubai_agent = get_dubai_agent()
                
                # Prepare context
                context = {
                    "user_location": st.session_state.user_location,
                    "location_context": st.session_state.location_context,
                    "chat_history": st.session_state.messages[-5:]  # Last 5 messages for context
                }
                
                # Get response
                response = dubai_agent.get_response(full_prompt, context)
                
                # Add affiliate links if applicable
                response = add_hotel_affiliate_link(response, prompt)
                response = add_orbitz_affiliate_link(response, prompt)
                response = add_flight_affiliate_link(response, prompt)
                
                # Debug logging for response length
                response_length = len(response) if response else 0
                print(f"DEBUG: Response length from agent: {response_length} characters")
                if response:
                    print(f"DEBUG: Response ends with: {response[-50:]}")
                
                # Validate response
                if not response or response.strip() == "":
                    response = "I apologize, but I received an empty response. Please try asking your question again."
                
                # Add main response to session state
                st.session_state.messages.append({"role": "assistant", "content": response})
                
                # Check if we should send CheapTickets CTA as separate message
                if should_send_cheaptickets_cta(prompt, st.session_state.messages):
                    cta_message = create_cheaptickets_cta_message()
                    st.session_state.messages.append(cta_message)
                    print(f"DEBUG-CHEAPTICKETS: Added CTA message for package-related query")
                
                print(f"DEBUG: Added response to session state, forcing rerun for complete display")
                st.rerun()
                
            except Exception as e:
                error_message = f"I apologize, but I'm having trouble processing your request right now. Please try again in a moment.\n\nError: {str(e)}"
                st.session_state.messages.append({"role": "assistant", "content": error_message})
                print(f"DEBUG: Added error message to session state, forcing rerun")
                st.rerun()

# Handle additional tabs if user is logged in
if current_user:
    # Tab 2: Trip Planning (Premium) or Get Premium
    with tab2:
        if is_user_premium(current_user['user_id']):
            # Premium Trip Planning Interface
            st.header("🗓️ AI-Powered Trip Planning")
            st.markdown(f"Welcome back, {current_user.get('first_name', 'Traveler')}! ✨ **PREMIUM**")
            
            trip_planner = get_trip_planner()
            trip_planner.show_trip_questionnaire()
        else:
            # Show pricing page for non-premium users
            show_pricing_page()
    
    # Tab 3: Account Management
    with tab3:
        st.header("⚙️ Account Settings")
        
        col1, col2 = st.columns([2, 1])
        
        with col1:
            st.subheader("👤 Profile Information")
            st.markdown(f"**Email:** {current_user['email']}")
            
            if current_user.get('first_name') or current_user.get('last_name'):
                name = f"{current_user.get('first_name', '')} {current_user.get('last_name', '')}".strip()
                st.markdown(f"**Name:** {name}")
            
            # Account created date
            if current_user.get('created_at'):
                st.markdown(f"**Member since:** {current_user['created_at'].strftime('%B %Y')}")
            
            # Subscription status
            st.markdown("---")
            st.subheader("🎯 Subscription Status")
            
            if is_user_premium(current_user['user_id']):
                subscription_status = "✅ **Trip Planning Premium** - Active"
                st.success(subscription_status)
                
                if st.button("🎛️ Manage Subscription", type="secondary"):
                    show_subscription_management()
            else:
                subscription_status = "🆓 **Free Plan** - Limited features"
                st.info(subscription_status)
                
                st.markdown("""
                **Free Plan includes:**
                - ✅ General Dubai advice and recommendations
                - ✅ Location-based suggestions
                - ✅ Q&A about attractions, dining, and activities
                
                **Upgrade to Premium for:**
                - 🌟 Personalized trip itineraries
                - 📅 Day-by-day planning
                - 💰 Budget optimization
                - 🎯 Interactive customization
                """)
                
                if st.button("🌟 Upgrade to Premium", type="primary"):
                    show_pricing_page()
        
        with col2:
            st.subheader("🚪 Account Actions")
            
            # Logout button
            if st.button("🚪 Logout", type="secondary", width="stretch"):
                auth_ui = get_auth_ui()
                auth_ui.logout()
                st.success("Logged out successfully!")
                st.rerun()
            
            # Premium status indicator
            st.markdown("---")
            subscription_badge_html = get_subscription_badge(current_user['user_id'])
            if subscription_badge_html:
                st.markdown(subscription_badge_html, unsafe_allow_html=True)

else:
    # Tab 2: Login for non-authenticated users
    with tab2:
        st.header("👤 Login to Your Account")
        
        auth_ui = get_auth_ui()
        
        # Show login form only
        if not auth_ui.check_authentication():
            auth_ui.render_login_form(form_key_suffix="main")
        else:
            st.success("You are now logged in!")
            st.rerun()
    
    # Tab 3: Create Account for non-authenticated users
    with tab3:
        st.header("📝 Create Your Account")
        
        auth_ui = get_auth_ui()
        
        # Show registration form
        if not auth_ui.check_authentication():
            auth_ui.render_registration_form(form_key_suffix="main")
        else:
            st.success("Account created successfully!")
            st.rerun()
    
    # Tab 4: Interactive Map for non-authenticated users
    with tab4:
        st.subheader("🗺️ Explore Dubai")
        st.markdown("""
        <div style="border: 2px solid #D4AF37; border-radius: 10px; overflow: hidden; box-shadow: 0 4px 15px rgba(212, 175, 55, 0.3);">
            <iframe 
                src="https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d462560.6828077403!2d54.94755911345196!3d25.075759405639312!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x3e5f43496ad9c645%3A0xbde66e502429251!2sDubai!5e0!3m2!1sen!2sae!4v1728050000000!5m2!1sen!2sae" 
                width="100%" 
                height="600" 
                style="border:0;" 
                allowfullscreen="" 
                loading="lazy" 
                referrerpolicy="no-referrer-when-downgrade"
                title="Interactive Dubai Map">
            </iframe>
        </div>
        """, unsafe_allow_html=True)
        
        st.info("💡 **Pro Tip:** Login or create an account to save your favorite locations and get personalized recommendations!")


# Cookie consent banner and legal footer integration
try:
    # Get current user for consent tracking
    current_user = get_current_user()
    user_id = current_user['user_id'] if current_user else None
    
    # Show cookie consent banner if needed
    consent_given = show_cookie_banner(user_id)
    
    # Legal footer with comprehensive links and modals
    render_legal_footer_with_modals()
    
except Exception as e:
    logger.error(f"Error with legal compliance features: {e}")
    # Fallback to simple footer if legal compliance fails
    st.markdown("---")
    st.markdown(
        """
        <div style='text-align: center; color: #666;'>
            <p>🇦🇪 Powered by AI • Your trusted Dubai companion</p>
            <p><em>For emergency services, dial 999 • Tourist helpline: 800 DUBAI (38224)</em></p>
        </div>
        """, 
        unsafe_allow_html=True
    )