import streamlit as st
from dubai_agent import DubaiAgent
from location_service import LocationService
from trip_planner import TripPlanner
import json

# Configure page
st.set_page_config(
    page_title="Dubai AI Assistant",
    page_icon="🏗️",
    layout="wide",
    initial_sidebar_state="expanded"
)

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

# Initialize session state
if 'messages' not in st.session_state:
    st.session_state.messages = []
    # Add welcome message
    welcome_msg = {
        "role": "assistant",
        "content": "🌟 Welcome to your comprehensive Dubai AI Assistant! I'm here to help you discover everything about Dubai - from personalized trip planning to real-time guidance. Whether you're a tourist, resident, or planning your first visit, I can provide location-aware recommendations and comprehensive information about dining, shopping, healthcare, government services, entertainment, transportation, and more.\n\n✨ Use the tabs above to access different features:\n- **Chat**: Ask me anything about Dubai\n- **Trip Planner**: Create personalized itineraries\n- **Area Guide**: Explore Dubai neighborhoods\n- **Emergency Info**: Essential contacts and safety information"
    }
    st.session_state.messages.append(welcome_msg)

if 'user_location' not in st.session_state:
    st.session_state.user_location = None

if 'location_context' not in st.session_state:
    st.session_state.location_context = ""

# Header
st.title("🏗️ Dubai AI Assistant")
st.markdown("*Your comprehensive guide to everything Dubai has to offer*")

# Navigation tabs
tab1, tab2, tab3, tab4 = st.tabs(["💬 Chat Assistant", "🗓️ Trip Planner", "📍 Area Guide", "🆘 Emergency Info"])

with tab1:
    # Main chat interface
    # Sidebar for location input
    with st.sidebar:
        st.header("📍 Location Settings")
        st.markdown("Share your location for personalized recommendations!")
        
        # Location input options
        location_option = st.radio(
            "How would you like to share your location?",
            ["Use My Current Location", "Manual Entry", "Popular Areas", "No Location"]
        )
        
        if location_option == "Use My Current Location":
            st.info("📱 **GPS Location Detection**")
            st.markdown("Click the button below to automatically detect your current location.")
            
            # GPS location detection interface
            if st.button("📍 Detect My Location", type="primary"):
                st.markdown("""
                <script>
                if (navigator.geolocation) {
                    navigator.geolocation.getCurrentPosition(function(position) {
                        const lat = position.coords.latitude;
                        const lng = position.coords.longitude;
                        
                        // Send coordinates to Streamlit
                        window.parent.postMessage({
                            type: 'gps_location',
                            latitude: lat,
                            longitude: lng
                        }, '*');
                    }, function(error) {
                        window.parent.postMessage({
                            type: 'gps_error',
                            error: error.message
                        }, '*');
                    });
                } else {
                    window.parent.postMessage({
                        type: 'gps_error',
                        error: 'Geolocation is not supported by this browser.'
                    }, '*');
                }
                </script>
                """, unsafe_allow_html=True)
                
                # Placeholder for GPS coordinates input (fallback)
                st.markdown("**Or enter coordinates manually:**")
                col1, col2 = st.columns(2)
                with col1:
                    manual_lat = st.number_input("Latitude", value=25.2048, format="%.6f", key="manual_lat")
                with col2:
                    manual_lng = st.number_input("Longitude", value=55.2708, format="%.6f", key="manual_lng")
                
                if st.button("Use These Coordinates"):
                    location_service = get_location_service()
                    result = location_service.process_gps_location(manual_lat, manual_lng)
                    
                    if result["success"]:
                        st.session_state.user_location = result["area"].replace('_', ' ').title()
                        st.session_state.location_context = f"near {st.session_state.user_location}"
                        st.success(f"📍 Location detected: {st.session_state.user_location}")
                        st.rerun()
                    else:
                        st.error(f"⚠️ {result['error']}")
                        if result["status"] == "outside_uae":
                            st.info("💡 You can still use this assistant to plan your Dubai trip!")
                        elif result["status"] == "outside_dubai":
                            st.info("💡 Providing general Dubai information for your visit!")
            
            st.markdown("---")
            
        elif location_option == "Manual Entry":
            user_input_location = st.text_input(
                "Enter your location in Dubai:",
                placeholder="e.g., Downtown Dubai, Dubai Marina, JBR..."
            )
            if user_input_location:
                st.session_state.user_location = user_input_location
                st.session_state.location_context = f"near {user_input_location}"
        
        elif location_option == "Popular Areas":
            popular_areas = [
                "Select an area...",
                "Downtown Dubai", "Dubai Marina", "Jumeirah Beach Residence (JBR)",
                "Business Bay", "DIFC", "Dubai Mall Area", "Burj Khalifa Area",
                "Palm Jumeirah", "Jumeirah", "Deira", "Bur Dubai", "Dubai Creek",
                "Al Barsha", "Dubai Investment Park", "Jumeirah Lake Towers",
                "Motor City", "Dubai Sports City", "Arabian Ranches",
                "Dubai Silicon Oasis", "International City", "Dubai Festival City"
            ]
            selected_area = st.selectbox("Choose a popular area:", popular_areas)
            if selected_area != "Select an area...":
                st.session_state.user_location = selected_area
                st.session_state.location_context = f"near {selected_area}"
        
        else:  # No Location
            st.session_state.user_location = None
            st.session_state.location_context = ""
        
        # Display current location
        if st.session_state.user_location:
            st.success(f"📍 Current location: {st.session_state.user_location}")
        else:
            st.info("🌍 No specific location set")
        
        st.markdown("---")
        
        # Quick action buttons
        st.markdown("**🚀 Quick Actions:**")
        
        if st.button("🍽️ Find Restaurants"):
            st.session_state.messages.append({
                "role": "user", 
                "content": f"Show me restaurants {st.session_state.location_context or 'in Dubai'}"
            })
            st.rerun()
        
        if st.button("🛍️ Shopping Areas"):
            st.session_state.messages.append({
                "role": "user", 
                "content": f"Where can I go shopping {st.session_state.location_context or 'in Dubai'}?"
            })
            st.rerun()
        
        if st.button("🎯 Top Attractions"):
            st.session_state.messages.append({
                "role": "user", 
                "content": f"What are the must-see attractions {st.session_state.location_context or 'in Dubai'}?"
            })
            st.rerun()
        
        if st.button("🚇 Transport Info"):
            st.session_state.messages.append({
                "role": "user", 
                "content": f"How do I get around Dubai from {st.session_state.user_location or 'my location'}?"
            })
            st.rerun()
        
        # Clear chat button
        st.markdown("---")
        if st.button("🗑️ Clear Chat History"):
            st.session_state.messages = [st.session_state.messages[0]]  # Keep welcome message
            st.rerun()

    # Display chat history
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # Chat input at bottom
    if prompt := st.chat_input("Ask me anything about Dubai..."):
        # Add location context if available
        full_prompt = prompt
        if st.session_state.location_context and "near" not in prompt.lower():
            full_prompt += f" {st.session_state.location_context}"
        
        # Add user message to chat history
        st.session_state.messages.append({"role": "user", "content": prompt})
        
        # Get AI response with thinking placeholder
        with st.spinner("Thinking..."):
            dubai_agent = get_dubai_agent()
            location_service = get_location_service()
            
            # Prepare context
            context = {
                "user_location": st.session_state.user_location,
                "location_context": st.session_state.location_context,
                "chat_history": st.session_state.messages[-5:]  # Last 5 messages for context
            }
            
            try:
                response = dubai_agent.get_response(full_prompt, context)
                
                # Add assistant response to chat history
                st.session_state.messages.append({"role": "assistant", "content": response})
                
                # Rerun to show updated conversation with input at bottom
                st.rerun()
                
            except Exception as e:
                error_message = "I apologize, but I'm having trouble processing your request right now. Please try again in a moment."
                st.session_state.messages.append({"role": "assistant", "content": error_message})
                st.rerun()

with tab2:
    # Trip Planning Interface
    trip_planner = get_trip_planner()
    trip_planner.show_trip_questionnaire()
    
with tab3:
    # Area Guide
    st.header("📍 Dubai Neighborhood Guide")
    st.markdown("Explore different areas of Dubai to find the perfect location for your stay and activities.")
    
    # Get neighborhoods data
    dubai_agent = get_dubai_agent()
    neighborhoods = dubai_agent.dubai_knowledge.knowledge_base.get('neighborhoods', {})
    
    # Area selector
    area_options = list(neighborhoods.keys())
    selected_area = st.selectbox(
        "Choose an area to explore:",
        [area.replace('_', ' ').title() for area in area_options],
        key="area_selector"
    )
    
    if selected_area:
        area_key = selected_area.lower().replace(' ', '_')
        if area_key in neighborhoods:
            area_info = neighborhoods[area_key]
            
            col1, col2 = st.columns([2, 1])
            
            with col1:
                st.subheader(f"🏙️ {selected_area}")
                st.write(area_info.get('vibe', ''))
                
                st.write(f"**🚇 Metro Access:** {area_info.get('metro_access', '')}")
                st.write(f"**🏖️ Beach Distance:** {area_info.get('beach_distance', '')}")
                st.write(f"**💰 Price Range:** {area_info.get('price_range', '')}")
                
                if 'key_attractions' in area_info:
                    st.write("**🎯 Key Attractions:**")
                    for attraction in area_info['key_attractions']:
                        st.write(f"• {attraction}")
                        
            with col2:
                st.info(f"**✨ Best For:**\n" + "\n".join([f"• {item}" for item in area_info.get('best_for', [])]))
                
                if 'accommodation_types' in area_info:
                    st.success(f"**🏨 Accommodation:**\n" + "\n".join([f"• {item}" for item in area_info['accommodation_types']]))

with tab4:
    # Emergency Information
    st.header("🆘 Emergency & Practical Information")
    
    col1, col2 = st.columns(2)
    
    dubai_agent = get_dubai_agent()
    emergency_info = dubai_agent.dubai_knowledge.knowledge_base.get('emergency_info', {})
    practicalities = dubai_agent.dubai_knowledge.knowledge_base.get('practicalities', {})
    
    with col1:
        st.subheader("📞 Emergency Contacts")
        
        if 'emergency_numbers' in emergency_info:
            for service, number in emergency_info['emergency_numbers'].items():
                st.write(f"**{service.replace('_', ' ').title()}:** {number}")
        
        st.subheader("🏥 Medical Facilities")
        if 'medical_facilities' in emergency_info:
            for facility in emergency_info['medical_facilities']:
                st.write(f"• {facility}")
                
        st.subheader("🏛️ Embassy Contacts")
        if 'embassies' in emergency_info:
            for embassy, contact in emergency_info['embassies'].items():
                if embassy != 'embassy_location':
                    st.write(f"**{embassy.replace('_', ' ').title()}:** {contact}")
    
    with col2:
        st.subheader("🌡️ Heat Safety")
        if 'heat_safety' in emergency_info:
            for tip in emergency_info['heat_safety']:
                st.write(f"• {tip}")
        
        st.subheader("📄 Lost Documents")
        if 'lost_documents' in emergency_info:
            for step in emergency_info['lost_documents']:
                st.write(f"• {step}")
        
        st.subheader("💊 Pharmacies")
        st.write(emergency_info.get('pharmacies', 'Available 24/7 in major areas'))
        
        # Quick practical info
        if 'connectivity' in practicalities:
            st.subheader("📱 Connectivity")
            conn_info = practicalities['connectivity']
            st.write(f"**Local SIM:** {conn_info.get('local_sim', '')}")
            st.write(f"**Data Costs:** {conn_info.get('data_costs', '')}")
        
        if 'power_adapters' in practicalities:
            st.subheader("🔌 Power & Adapters")
            power_info = practicalities['power_adapters']
            st.write(f"**Plug Type:** {power_info.get('plug_type', '')}")
            st.write(f"**Voltage:** {power_info.get('voltage', '')}")

# Footer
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