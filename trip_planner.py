import streamlit as st
import json
from datetime import datetime, timedelta
from dubai_knowledge import DubaiKnowledge

class TripPlanner:
    def __init__(self):
        self.knowledge = DubaiKnowledge()
        
    def show_trip_questionnaire(self):
        """Display interactive trip planning questionnaire"""
        st.header("🗓️ Plan Your Perfect Dubai Trip")
        st.markdown("Let's create a personalized itinerary just for you! Answer a few questions to get started.")
        
        with st.form("trip_questionnaire"):
            col1, col2 = st.columns(2)
            
            with col1:
                # Basic trip details
                st.subheader("📅 Trip Basics")
                
                # Travel dates
                visit_month = st.selectbox(
                    "When are you planning to visit?",
                    ["January", "February", "March", "April", "May", "June",
                     "July", "August", "September", "October", "November", "December"],
                    index=datetime.now().month - 1
                )
                
                duration = st.selectbox(
                    "How many days will you stay?",
                    ["1-2 days", "3-4 days", "5-7 days", "1 week", "More than 1 week"]
                )
                
                # Budget
                budget = st.selectbox(
                    "What's your approximate budget per person per day?",
                    ["Budget (Under AED 300)", "Mid-range (AED 300-800)", 
                     "Luxury (AED 800-1500)", "Ultra-luxury (Above AED 1500)"]
                )
                
                # Group type
                group_type = st.selectbox(
                    "Who are you traveling with?",
                    ["Solo travel", "Couple", "Family with young kids", 
                     "Family with teens", "Friends group", "Business/colleagues"]
                )
                
            with col2:
                # Interests and preferences
                st.subheader("🎯 Your Interests")
                
                interests = st.multiselect(
                    "What interests you most? (Select all that apply)",
                    ["Culture & Heritage", "Beaches & Water sports", "Shopping & Malls",
                     "Food & Dining", "Architecture & Modern sights", "Adventure sports",
                     "Family entertainment", "Nightlife & Entertainment", "Desert experiences",
                     "Art & Museums", "Business & Networking", "Wellness & Spas"]
                )
                
                # Pace preference
                pace = st.radio(
                    "What's your preferred travel pace?",
                    ["Relaxed - lots of downtime", "Moderate - balanced sightseeing", 
                     "Fast-paced - maximum activities"]
                )
                
                # Dietary restrictions
                dietary = st.multiselect(
                    "Any dietary restrictions? (Optional)",
                    ["Vegetarian", "Vegan", "Halal only", "Gluten-free", 
                     "Lactose-free", "Nut allergies", "None"]
                )
                
                # Mobility considerations
                mobility = st.multiselect(
                    "Any accessibility needs? (Optional)",
                    ["Walking limitations", "Need elevator access", "Stroller required",
                     "Wheelchair accessible", "None"]
                )
            
            # Submit button
            submitted = st.form_submit_button("🎯 Generate My Itinerary", type="primary")
            
            if submitted:
                # Process the responses and generate itinerary
                user_preferences = {
                    'visit_month': visit_month,
                    'duration': duration,
                    'budget': budget,
                    'group_type': group_type,
                    'interests': interests,
                    'pace': pace,
                    'dietary': dietary,
                    'mobility': mobility
                }
                
                return self.generate_personalized_itinerary(user_preferences)
        
        return None
    
    def generate_personalized_itinerary(self, preferences):
        """Generate a personalized itinerary based on user preferences"""
        st.success("✅ Great! Here's your personalized Dubai itinerary:")
        
        # Analyze preferences to determine itinerary type
        itinerary_type = self._determine_itinerary_type(preferences)
        
        # Display itinerary recommendations
        self._show_itinerary_recommendations(preferences, itinerary_type)
        
        # Show accommodation suggestions
        self._show_accommodation_suggestions(preferences)
        
        # Display transport recommendations
        self._show_transport_recommendations(preferences)
        
        # Show seasonal considerations
        self._show_seasonal_tips(preferences['visit_month'])
        
        return preferences
    
    def _determine_itinerary_type(self, preferences):
        """Determine the best itinerary type based on preferences"""
        interests = preferences.get('interests', [])
        group_type = preferences.get('group_type', '')
        budget = preferences.get('budget', '')
        
        # Family focus
        if 'Family' in group_type or 'Family entertainment' in interests:
            return 'family_first'
        
        # Luxury focus
        if 'Ultra-luxury' in budget or 'Luxury' in budget:
            return 'luxury_weekend'
        
        # Culture focus
        if 'Culture & Heritage' in interests and len([i for i in interests if 'Culture' in i or 'Art' in i]) > 1:
            return 'culture_deep'
        
        # Beach focus
        if 'Beaches' in str(interests) and 'Water sports' in str(interests):
            return 'beach_heavy'
        
        # Shopping focus
        if 'Shopping' in str(interests) and len(interests) <= 2:
            return 'mall_tour'
        
        # Architecture focus
        if 'Architecture' in str(interests) and 'Modern sights' in str(interests):
            return 'architecture_focus'
        
        # Default comprehensive itinerary
        return 'comprehensive'
    
    def _show_itinerary_recommendations(self, preferences, itinerary_type):
        """Display detailed itinerary recommendations"""
        st.subheader(f"🎯 Your {itinerary_type.replace('_', ' ').title()} Itinerary")
        
        duration_days = self._get_duration_days(preferences['duration'])
        
        # Get itinerary from knowledge base
        detailed_itineraries = self.knowledge.knowledge_base['pre_trip_planning'].get('detailed_itineraries', {})
        
        if itinerary_type in detailed_itineraries:
            itinerary = detailed_itineraries[itinerary_type]
            
            for day_key, day_info in list(itinerary.items())[:duration_days]:
                day_num = day_key.replace('day', 'Day ')
                
                with st.expander(f"📅 {day_num} - Total Cost: {day_info.get('total_cost', 'Cost varies')}", expanded=True):
                    col1, col2 = st.columns([2, 1])
                    
                    with col1:
                        st.write(f"**🌅 Morning:** {day_info.get('morning', 'Flexible time')}")
                        st.write(f"**☀️ Afternoon:** {day_info.get('afternoon', 'Continue activities')}")
                        st.write(f"**🌆 Evening:** {day_info.get('evening', 'Relax and dine')}")
                    
                    with col2:
                        st.info(f"🚗 **Transport:** {day_info.get('transport', 'As needed')}")
                        
                        if preferences.get('dietary') and 'None' not in preferences['dietary']:
                            st.success(f"🍽️ **Dietary:** {', '.join(preferences['dietary'])} options available")
        else:
            st.warning("Custom itinerary generation coming soon! For now, here are some general recommendations.")
            self._show_general_recommendations(preferences)
    
    def _show_accommodation_suggestions(self, preferences):
        """Show personalized accommodation recommendations"""
        st.subheader("🏨 Where to Stay")
        
        budget = preferences.get('budget', '')
        group_type = preferences.get('group_type', '')
        interests = preferences.get('interests', [])
        
        # Get neighborhood data
        neighborhoods = self.knowledge.knowledge_base.get('neighborhoods', {})
        
        recommended_areas = []
        
        # Logic for area recommendations
        if 'Beaches' in str(interests):
            recommended_areas.extend(['marina_jbr', 'jumeirah', 'palm_jumeirah'])
        if 'Culture' in str(interests):
            recommended_areas.extend(['deira_old_dubai', 'downtown_dubai'])
        if 'Shopping' in str(interests):
            recommended_areas.extend(['downtown_dubai', 'city_walk'])
        if 'Budget' in budget:
            recommended_areas.extend(['deira_old_dubai', 'business_bay'])
        if 'Luxury' in budget or 'Ultra-luxury' in budget:
            recommended_areas.extend(['palm_jumeirah', 'downtown_dubai', 'jumeirah'])
        if 'Family' in group_type:
            recommended_areas.extend(['marina_jbr', 'jumeirah'])
        
        # Remove duplicates and get top 3
        recommended_areas = list(dict.fromkeys(recommended_areas))[:3]
        
        if not recommended_areas:
            recommended_areas = ['downtown_dubai', 'marina_jbr', 'business_bay']
        
        cols = st.columns(len(recommended_areas))
        
        for i, area in enumerate(recommended_areas):
            if area in neighborhoods:
                area_info = neighborhoods[area]
                with cols[i]:
                    st.info(f"""
                    **{area.replace('_', ' ').title()}**
                    
                    {area_info.get('vibe', '')}
                    
                    🚇 **Metro:** {area_info.get('metro_access', '')}
                    
                    🏖️ **Beach:** {area_info.get('beach_distance', '')}
                    
                    💰 **Price:** {area_info.get('price_range', '')}
                    
                    ✨ **Best For:** {', '.join(area_info.get('best_for', []))}
                    """)
    
    def _show_transport_recommendations(self, preferences):
        """Show transport guidance based on preferences"""
        st.subheader("🚗 Getting Around Dubai")
        
        budget = preferences.get('budget', '')
        mobility = preferences.get('mobility', [])
        group_type = preferences.get('group_type', '')
        
        # Get transport info
        transport_info = self.knowledge.knowledge_base.get('transport_guidance', {})
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.write("**🚇 Recommended Transport Options:**")
            
            if 'Budget' in budget:
                st.success("**Metro + Bus System**")
                st.write("- Most economical option")
                st.write("- Nol card: AED 25 (includes AED 19 credit)")
                st.write("- Day pass: AED 22 for unlimited rides")
                
            elif 'Walking limitations' in mobility or 'wheelchair' in str(mobility).lower():
                st.success("**Taxi + Ride-hail Apps**")
                st.write("- Most comfortable for mobility needs")
                st.write("- All RTA taxis wheelchair accessible")
                st.write("- Average trip: AED 25-60")
                
            elif 'Family' in group_type:
                st.success("**Mix of Metro + Taxi**")
                st.write("- Metro for main attractions")
                st.write("- Taxi for convenience with kids")
                st.write("- Consider day passes for metro")
            else:
                st.success("**Metro System (Recommended)**")
                st.write("- Clean, efficient, and affordable")
                st.write("- Covers most major attractions")
                st.write("- Air conditioned and comfortable")
        
        with col2:
            st.write("**📱 Essential Apps:**")
            st.write("- **RTA Dubai:** Official transport app")
            st.write("- **Careem/Uber:** Ride-hailing")
            st.write("- **Hala Taxi:** Official RTA taxi booking")
            st.write("- **S'hail:** Marine transport")
    
    def _show_seasonal_tips(self, visit_month):
        """Show month-specific tips and considerations"""
        st.subheader(f"🌡️ {visit_month} Travel Tips")
        
        # Weather guidance
        hot_months = ['June', 'July', 'August', 'September']
        cool_months = ['December', 'January', 'February']
        warm_months = ['March', 'April', 'May', 'October', 'November']
        
        col1, col2 = st.columns(2)
        
        with col1:
            if visit_month in hot_months:
                st.warning("**🌡️ Hot Season (35-45°C)**")
                st.write("- Stay indoors 11 AM - 4 PM")
                st.write("- Drink 3-4 liters of water daily")
                st.write("- Lightweight, breathable clothing")
                st.write("- Focus on indoor attractions")
                
            elif visit_month in cool_months:
                st.success("**❄️ Perfect Weather (15-25°C)**")
                st.write("- Ideal for outdoor activities")
                st.write("- Light jacket for evenings")
                st.write("- Best time for desert safaris")
                st.write("- Great for walking tours")
                
            else:
                st.info("**🌤️ Warm & Pleasant (25-35°C)**")
                st.write("- Good balance of indoor/outdoor")
                st.write("- Morning and evening activities ideal")
                st.write("- Comfortable for most attractions")
                st.write("- Pool and beach weather")
        
        with col2:
            # Events and special considerations
            st.write("**🎭 What's Happening:**")
            
            seasonal_events = self.knowledge.knowledge_base.get('activities_events', {}).get('seasonal_events', {})
            
            month_events = {
                'January': ['Dubai Shopping Festival'],
                'February': ['Dubai Shopping Festival', 'Dubai Food Festival'],
                'March': ['Dubai Food Festival'],
                'June': ['Dubai Summer Surprises'],
                'July': ['Dubai Summer Surprises'],
                'August': ['Dubai Summer Surprises'],
                'December': ['Dubai Shopping Festival preparation']
            }
            
            if visit_month in month_events:
                for event in month_events[visit_month]:
                    st.write(f"- {event}")
            else:
                st.write("- Regular attractions and activities")
                st.write("- Check local events calendar")
    
    def _get_duration_days(self, duration_str):
        """Convert duration string to number of days"""
        if '1-2' in duration_str:
            return 2
        elif '3-4' in duration_str:
            return 3
        elif '5-7' in duration_str:
            return 5
        elif '1 week' in duration_str:
            return 7
        else:
            return 5
    
    def _show_general_recommendations(self, preferences):
        """Show general recommendations when specific itinerary not available"""
        interests = preferences.get('interests', [])
        
        st.write("**Based on your interests, here are some personalized recommendations:**")
        
        if 'Culture' in str(interests):
            st.write("🏛️ **Cultural Highlights:** Al Fahidi District, Dubai Museum, Gold & Spice Souks")
        
        if 'Beaches' in str(interests):
            st.write("🏖️ **Beach Experiences:** JBR Beach, Kite Beach, La Mer")
        
        if 'Shopping' in str(interests):
            st.write("🛍️ **Shopping Destinations:** Dubai Mall, Mall of the Emirates, Traditional Souks")
        
        if 'Food' in str(interests):
            st.write("🍽️ **Dining Experiences:** Local Emirati cuisine, International fine dining, Street food")