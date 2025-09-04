import streamlit as st
from dubai_agent import DubaiAgent
from location_service import LocationService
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

# Initialize session state
if 'messages' not in st.session_state:
    st.session_state.messages = []
    # Add welcome message
    welcome_msg = {
        "role": "assistant",
        "content": "🌟 Welcome to your Dubai AI Assistant! I'm here to help you discover everything about Dubai - from hidden gems to essential services. Whether you're a tourist, resident, or national, I can provide location-aware recommendations and comprehensive information about dining, shopping, healthcare, government services, education, entertainment, transportation, housing, business, and more.\n\nTo get started, you can share your current location or area of interest in Dubai, and I'll provide personalized recommendations just for you!"
    }
    st.session_state.messages.append(welcome_msg)

if 'user_location' not in st.session_state:
    st.session_state.user_location = None

if 'location_context' not in st.session_state:
    st.session_state.location_context = ""

# Header
st.title("🏗️ Dubai AI Assistant")
st.markdown("*Your friendly guide to everything Dubai has to offer*")

# Sidebar for location input
with st.sidebar:
    st.header("📍 Location Settings")
    st.markdown("Share your location for personalized recommendations!")
    
    # Location input options
    location_option = st.radio(
        "How would you like to share your location?",
        ["Manual Entry", "Popular Areas", "No Location"]
    )
    
    if location_option == "Manual Entry":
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
    
    else:
        st.session_state.user_location = None
        st.session_state.location_context = ""
    
    if st.session_state.user_location:
        st.success(f"📍 Location set: {st.session_state.user_location}")
    
    # Quick topic buttons
    st.header("🔥 Quick Topics")
    topics = [
        "🍽️ Dining & Food",
        "🛍️ Shopping",
        "🏥 Healthcare",
        "🏛️ Government Services",
        "🎓 Education",
        "🎭 Entertainment",
        "🚗 Transportation",
        "🏠 Housing",
        "💼 Business"
    ]
    
    for topic in topics:
        if st.button(topic, use_container_width=True):
            topic_query = f"Tell me about {topic.split(' ', 1)[1].lower()} in Dubai"
            if st.session_state.location_context:
                topic_query += f" {st.session_state.location_context}"
            
            # Add user message
            st.session_state.messages.append({
                "role": "user", 
                "content": topic_query
            })
            st.rerun()

# Main chat interface
st.header("💬 Chat")

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
if prompt := st.chat_input("Ask me anything about Dubai..."):
    # Add location context if available
    full_prompt = prompt
    if st.session_state.location_context and "near" not in prompt.lower():
        full_prompt += f" {st.session_state.location_context}"
    
    # Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": prompt})
    
    # Display user message
    with st.chat_message("user"):
        st.markdown(prompt)
    
    # Get AI response
    with st.chat_message("assistant"):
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
                st.markdown(response)
                
                # Add assistant response to chat history
                st.session_state.messages.append({"role": "assistant", "content": response})
                
            except Exception as e:
                error_message = "I apologize, but I'm having trouble processing your request right now. Please try again in a moment."
                st.error(error_message)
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

# Clear chat button
if st.sidebar.button("🗑️ Clear Chat History"):
    st.session_state.messages = [st.session_state.messages[0]]  # Keep welcome message
    st.rerun()
