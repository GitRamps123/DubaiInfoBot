import streamlit as st
from dubai_agent import DubaiAgent
from location_service import LocationService
import streamlit.components.v1 as components
import json

# Configure page
st.set_page_config(
    page_title="Visit Dubai AI Agent",
    page_icon="🌆",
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

def display_long_response(content, max_chunk_size=100):
    """MARKDOWN-AWARE chunking that never breaks bold formatting"""
    print(f"DEBUG: MARKDOWN-AWARE - Input response length: {len(content)} characters")
    print(f"DEBUG: MARKDOWN-AWARE - Response preview: '{content[:100]}...'")
    print(f"DEBUG: MARKDOWN-AWARE - Response ending: '...{content[-100:]}'")
    
    # Ultra-aggressive: chunk ANY response over 100 characters
    if len(content) <= 100:
        print(f"DEBUG: MARKDOWN-AWARE - Tiny response, using single st.write")
        st.write(content)
        return
    
    # Markdown-aware chunking that preserves **bold** tokens as units
    import re
    
    # Split content into tokens: words and complete **bold** units
    bold_pattern = r'\*\*[^*]+\*\*'
    tokens = []
    last_end = 0
    
    # Find all bold patterns first
    for match in re.finditer(bold_pattern, content):
        # Add text before this bold pattern
        before_text = content[last_end:match.start()]
        if before_text.strip():
            tokens.extend(before_text.split())
        
        # Add the complete bold token as a single unit
        bold_token = match.group()
        tokens.append(bold_token)
        last_end = match.end()
    
    # Add any remaining text after the last bold pattern
    remaining_text = content[last_end:]
    if remaining_text.strip():
        tokens.extend(remaining_text.split())
    
    # Now chunk the tokens, never breaking bold units
    chunks = []
    current_chunk = ""
    max_chunk_chars = 150  # Larger chunks since we preserve markdown integrity
    
    for token in tokens:
        # Test adding this token
        test_chunk = current_chunk + (" " if current_chunk else "") + token
        
        if len(test_chunk) > max_chunk_chars and current_chunk:
            # Current chunk is full, save it and start new one
            chunks.append(current_chunk.strip())
            current_chunk = token
        else:
            # Add token to current chunk
            current_chunk = test_chunk
    
    # Add final chunk
    if current_chunk.strip():
        chunks.append(current_chunk.strip())
    
    print(f"DEBUG: MARKDOWN-AWARE - Split {len(content)} char response into {len(chunks)} markdown-preserving chunks")
    
    # Display each chunk using st.write() 
    for i, chunk in enumerate(chunks):
        print(f"DEBUG: MARKDOWN-AWARE - About to display chunk {i+1}/{len(chunks)}: {len(chunk)} characters")
        print(f"DEBUG: MARKDOWN-AWARE - Chunk {i+1} preview: '{chunk[:50]}...'")
        st.write(chunk)
        print(f"DEBUG: MARKDOWN-AWARE - Successfully displayed chunk {i+1}/{len(chunks)}")
    
    print(f"DEBUG: MARKDOWN-AWARE - COMPLETED displaying all {len(chunks)} chunks")


# Initialize session state
if 'messages' not in st.session_state:
    st.session_state.messages = []
    # Add welcome message
    welcome_msg = {
        "role": "assistant",
        "content": "🌟 Visit Dubai AI Agent is a digital assistant built to help tourists and visitors get clear, reliable answers about Dubai. From planning your trip to navigating the city and discovering attractions, it provides quick, friendly support whenever you need it.\n\n💬 Start by asking me anything about Dubai or share your location for personalized recommendations!"
    }
    st.session_state.messages.append(welcome_msg)

if 'user_location' not in st.session_state:
    st.session_state.user_location = None

if 'location_context' not in st.session_state:
    st.session_state.location_context = ""

# Header
st.title("🌆 Visit Dubai AI Agent")
st.markdown("*Your AI assistant for every Dubai visitor question.*")

# Navigation tabs
tab1 = st.tabs(["💬 Chat Assistant"])[0]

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
            st.markdown("Share your coordinates to get location-aware recommendations!")
            
            # Manual coordinate input with smart detection
            st.markdown("**Enter your GPS coordinates:**")
            col1, col2 = st.columns(2)
            with col1:
                user_lat = st.number_input(
                    "Latitude", 
                    value=None,
                    placeholder="25.2048",
                    format="%.6f", 
                    key="user_lat",
                    help="Your current latitude"
                )
            with col2:
                user_lng = st.number_input(
                    "Longitude", 
                    value=None,
                    placeholder="55.2708",
                    format="%.6f", 
                    key="user_lng",
                    help="Your current longitude"
                )
            
            if st.button("📍 Set My Location", type="primary") and user_lat and user_lng:
                location_service = get_location_service()
                result = location_service.process_gps_location(user_lat, user_lng)
                
                if result["success"]:
                    area_name = result["area"].replace('_', ' ').title()
                    st.session_state.user_location = area_name
                    st.session_state.location_context = f"near {area_name}"
                    distance = result.get("distance_to_center", 0)
                    st.success(f"📍 Location detected: {area_name} (≈{distance:.1f}km from Dubai center)")
                    st.rerun()
                else:
                    st.error(f"⚠️ {result['error']}")
                    if result["status"] == "outside_uae":
                        st.info("💡 You can still use this assistant to plan your Dubai trip!")
                    elif result["status"] == "outside_dubai":
                        st.info("💡 Providing general Dubai information for your visit!")
            
            # Browser geolocation instructions
            with st.expander("🔍 How to get your GPS coordinates"):
                st.markdown("""
                **On Mobile:**
                - iPhone: Settings → Privacy & Security → Location Services → Enable
                - Android: Settings → Location → Turn on location
                - Open Google Maps, tap blue dot, coordinates shown at bottom
                
                **On Desktop:**
                - Open Google Maps at maps.google.com
                - Right-click your location → "What's here?"
                - Coordinates appear at bottom of screen
                
                **Browser Location:**
                - Allow location access when prompted
                - Most browsers show coordinates in developer tools (F12)
                """)
            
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
            query = f"Show me restaurants {st.session_state.location_context or 'in Dubai'}"
            st.session_state.messages.append({"role": "user", "content": query})
            # Set a flag to process this query
            st.session_state.quick_action_query = query
            st.rerun()
        
        if st.button("🛍️ Shopping Areas"):
            query = f"Where can I go shopping {st.session_state.location_context or 'in Dubai'}?"
            st.session_state.messages.append({"role": "user", "content": query})
            st.session_state.quick_action_query = query
            st.rerun()
        
        if st.button("🎯 Top Attractions"):
            query = f"What are the must-see attractions {st.session_state.location_context or 'in Dubai'}?"
            st.session_state.messages.append({"role": "user", "content": query})
            st.session_state.quick_action_query = query
            st.rerun()
        
        if st.button("🚇 Transport Info"):
            query = f"How do I get around Dubai from {st.session_state.user_location or 'my location'}?"
            st.session_state.messages.append({"role": "user", "content": query})
            st.session_state.quick_action_query = query
            st.rerun()
        
        # New chat button
        st.markdown("---")
        if st.button("🆕 New Chat", type="secondary", use_container_width=True):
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
                
                # Debug logging for response length
                response_length = len(response) if response else 0
                print(f"DEBUG: Quick Action Response length: {response_length} characters")
                
                st.session_state.messages.append({"role": "assistant", "content": response})
                st.rerun()
            except Exception as e:
                error_message = "I apologize, but I'm having trouble processing your request right now. Please try again in a moment."
                st.session_state.messages.append({"role": "assistant", "content": error_message})
                st.rerun()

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
        
        # Display the user message immediately
        with st.chat_message("user"):
            st.markdown(prompt)
        
        # Get AI response with thinking placeholder
        with st.chat_message("assistant"):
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
                    
                    # Debug logging for response length
                    response_length = len(response) if response else 0
                    print(f"DEBUG: Response length from agent: {response_length} characters")
                    if response:
                        print(f"DEBUG: Response ends with: {response[-50:]}")
                    
                    # Validate response
                    if not response or response.strip() == "":
                        response = "I apologize, but I received an empty response. Please try asking your question again."
                    
                    # Display the response using unified function
                    display_long_response(response)
                    
                    # Add assistant response to chat history
                    st.session_state.messages.append({"role": "assistant", "content": response})
                    
                except Exception as e:
                    error_message = f"I apologize, but I'm having trouble processing your request right now. Please try again in a moment.\n\nError: {str(e)}"
                    st.markdown(error_message)
                    st.session_state.messages.append({"role": "assistant", "content": error_message})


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