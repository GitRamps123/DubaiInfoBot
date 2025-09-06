import trafilatura
import requests
from datetime import datetime, timedelta
import json
import re

class DubaiWebEnhancer:
    def __init__(self):
        self.cache = {}
        self.cache_duration = timedelta(hours=6)  # Cache for 6 hours
        
        # Reliable Dubai information sources
        self.dubai_sources = {
            'events': [
                'https://www.dubaitourism.ae/en/things-to-do/events',
                'https://www.visitdubai.com/en/things-to-do/events'
            ],
            'attractions': [
                'https://www.dubaitourism.ae/en/things-to-do/attractions',
                'https://www.visitdubai.com/en/things-to-do/attractions'
            ],
            'restaurants': [
                'https://www.zomato.com/dubai',
                'https://www.timeoutdubai.com/restaurants'
            ],
            'weather': [
                'https://www.dubaiairports.ae/weather'
            ]
        }
    
    def get_website_content(self, url):
        """Extract clean text content from a website"""
        try:
            # Check cache first
            cache_key = f"{url}_{datetime.now().strftime('%Y-%m-%d-%H')}"
            if cache_key in self.cache:
                cached_time, content = self.cache[cache_key]
                if datetime.now() - cached_time < self.cache_duration:
                    return content
            
            # Fetch fresh content
            downloaded = trafilatura.fetch_url(url)
            if downloaded:
                text = trafilatura.extract(downloaded)
                if text:
                    # Cache the result
                    self.cache[cache_key] = (datetime.now(), text)
                    return text
            return None
        except Exception as e:
            print(f"Error fetching {url}: {e}")
            return None
    
    def get_current_events(self):
        """Get current events and activities in Dubai"""
        events_info = []
        for url in self.dubai_sources.get('events', []):
            content = self.get_website_content(url)
            if content:
                events_info.append({
                    'source': url,
                    'content': content[:1000],  # First 1000 chars
                    'updated': datetime.now().isoformat()
                })
        return events_info
    
    def get_weather_update(self):
        """Get current weather information"""
        weather_info = []
        for url in self.dubai_sources.get('weather', []):
            content = self.get_website_content(url)
            if content:
                weather_info.append({
                    'source': url,
                    'content': content[:500],  # First 500 chars
                    'updated': datetime.now().isoformat()
                })
        return weather_info
    
    def get_restaurant_updates(self):
        """Get latest restaurant information"""
        restaurant_info = []
        for url in self.dubai_sources.get('restaurants', []):
            content = self.get_website_content(url)
            if content:
                restaurant_info.append({
                    'source': url,
                    'content': content[:800],  # First 800 chars
                    'updated': datetime.now().isoformat()
                })
        return restaurant_info
    
    def enhance_knowledge_with_web_data(self, query_type=None):
        """
        Enhance knowledge base with fresh web data
        query_type: 'events', 'weather', 'restaurants', 'attractions', or None for all
        """
        enhanced_data = {
            'last_updated': datetime.now().isoformat(),
            'web_enhanced': True
        }
        
        if not query_type or query_type == 'events':
            enhanced_data['current_events'] = self.get_current_events()
        
        if not query_type or query_type == 'weather':
            enhanced_data['weather_update'] = self.get_weather_update()
        
        if not query_type or query_type == 'restaurants':
            enhanced_data['restaurant_updates'] = self.get_restaurant_updates()
        
        return enhanced_data
    
    def search_specific_info(self, search_url, keywords=None):
        """
        Search for specific information from a given URL
        """
        content = self.get_website_content(search_url)
        if content and keywords:
            # Simple keyword matching
            relevant_sections = []
            lines = content.split('\n')
            for i, line in enumerate(lines):
                if any(keyword.lower() in line.lower() for keyword in keywords):
                    # Get context around the match
                    start = max(0, i-2)
                    end = min(len(lines), i+3)
                    context = '\n'.join(lines[start:end])
                    relevant_sections.append(context)
            
            return {
                'url': search_url,
                'relevant_content': relevant_sections[:3],  # Top 3 matches
                'updated': datetime.now().isoformat()
            }
        
        return {'url': search_url, 'content': content[:1000] if content else None}

# Example usage function for the Dubai agent
def get_web_enhanced_info(query, query_type=None):
    """
    Function to be called by Dubai Agent for web-enhanced responses
    """
    enhancer = DubaiWebEnhancer()
    
    # Get enhanced data based on query type
    if 'event' in query.lower() or 'happening' in query.lower():
        return enhancer.enhance_knowledge_with_web_data('events')
    elif 'weather' in query.lower() or 'temperature' in query.lower():
        return enhancer.enhance_knowledge_with_web_data('weather')
    elif 'restaurant' in query.lower() or 'dining' in query.lower():
        return enhancer.enhance_knowledge_with_web_data('restaurants')
    else:
        return enhancer.enhance_knowledge_with_web_data()