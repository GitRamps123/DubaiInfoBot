# Visit Dubai AI Agent

## Overview

The Visit Dubai AI Agent is a Streamlit-based chatbot application designed to provide comprehensive information about Dubai and the UAE. The application serves as a specialized assistant for tourists, residents, and nationals, offering personalized recommendations based on user location and queries. The system focuses exclusively on Dubai-related topics including dining, shopping, healthcare, government services, transportation, attractions, and cultural information.

## User Preferences

Preferred communication style: Simple, everyday language.

## System Architecture

### Frontend Architecture
The application uses a **simplified single-process Streamlit architecture** for optimal performance and reliability:

- **Streamlit Application** (port 5000): All-in-one application serving both landing page and interactive chat interface
- **Landing Page**: Integrated into Streamlit via query parameters (`/` shows landing, `/?page=app` shows chat interface)
- **Native WebSocket Support**: Built-in Streamlit WebSocket handling eliminates need for manual proxying
- **Simplified Deployment**: Single process simplifies Replit workflow management and reduces resource overhead

### Backend Architecture
The core system follows a **modular service-oriented architecture** with three main components:

- **DubaiAgent**: The main conversational AI agent that interfaces with OpenAI's GPT-5 model
- **LocationService**: Handles location normalization, area mapping, and geographical context
- **DubaiKnowledge**: Provides structured knowledge base about Dubai's various domains

The architecture employs **caching mechanisms** through Streamlit's `@st.cache_resource` decorator to optimize performance and reduce API calls.

### Data Storage Solutions
The system uses **PostgreSQL database** for user accounts, authentication, payment subscriptions, security audit logs, and legal compliance tracking. Session-specific data (conversation history, location context) is stored in Streamlit session state. Dubai knowledge base is structured as in-memory dictionaries within service classes for fast access.

### AI Integration
The application integrates with **OpenAI's GPT-5 API** for natural language processing and response generation. The AI agent is configured with a comprehensive system prompt that enforces Dubai-specific scope and maintains consistent response quality.

### Knowledge Management
A structured knowledge base covers key Dubai domains including dining, shopping, transportation, healthcare, attractions, government services, and residential areas. The system implements intelligent query matching and context-aware information retrieval.

## External Dependencies

### AI Services
- **OpenAI API**: GPT-5 model for conversational AI capabilities
- **API Key Management**: Environment variable-based authentication

### Python Libraries
- **Streamlit**: Web application framework for interactive UI
- **OpenAI Python SDK**: Official client library for OpenAI API integration

### Development Environment
- **Python Runtime**: Core application runtime
- **Environment Variables**: Secure API key storage and configuration management

### SEO & Marketing
- **Static Landing Page**: Professional HTML/CSS landing page at root URL optimized for search engines
- **Meta Tags**: JavaScript-injected SEO meta tags into document head (description, keywords, Open Graph, Twitter Cards)
- **Structured Data**: JSON-LD schema markup for better search engine understanding
- **Google Analytics Ready**: Placeholder for tracking code (user needs to add GA_MEASUREMENT_ID)
- **Dubai Keywords**: Optimized for "Dubai travel", "Dubai AI assistant", "Dubai trip planner" searches

### UI/UX Enhancements (October 2025)
- **Hero Image**: Dubai skyline from Unsplash with accessibility attributes (aria-label)
- **Video Integration**: YouTube promo video embed showcasing Dubai
- **Sustainable Travel Section**: Three-column eco-friendly tips (transport, responsible tourism, water conservation)
- **Enhanced Why Choose**: Three benefits highlighting AI insights, real-time updates, and seamless integration
- **Interactive Map**: Google Maps iframe in expandable section on app page for location exploration
- **Theme Optimization**: Updated config.toml with high-contrast gold (#D4AF37) and dark theme for accessibility
- **Visual Consistency**: Gold and black luxury theme maintained across all new UI elements
- **Compact Footer**: Reduced padding (15px vs 30px), gold-themed links and compliance badges for visual consistency
- **Clean Sidebar**: Removed account/login panel from sidebar, keeping only helpful travel links for cleaner UX
- **Prominent CTA**: Enlarged "Start Exploring Dubai" button (1.5em font, 70px height) with gradient background
- **Minimal Top Padding**: Reduced gaps at top of both landing and app pages (1rem padding) for modern, spacious feel
- **Footer Button Styling**: Custom CSS targeting Streamlit buttons (data-testid=stBaseButton-secondary) to display in gold theme colors

### Security & Compliance
- **Authentication**: bcrypt password hashing, JWT session management, rate limiting (5 attempts/5min)
- **Payment Security**: PCI-compliant Stripe integration for subscriptions ($9.99/month)
- **Legal Framework**: Privacy Policy, Terms of Service, Cookie Policy, GDPR/CCPA compliance features
- **Security Monitoring**: Comprehensive audit logging, IP tracking, brute force protection (3,791 lines of security code)

### Verification Status
- **Website Verification**: DNS verification implemented for production deployment
- **Affiliate Integration**: Fully operational with Hotels.com, CheapTickets, and partner links
- **Payment System**: Stripe integration complete (requires API keys for activation)

The application combines enterprise-grade security with SEO-optimized marketing, offering both free Chat Assistant and premium Trip Planning ($9.99/month) tiers.

## Cost Optimization (September 2025)

### Implemented Cost Controls
To manage autoscale deployment costs, the following optimizations have been implemented:

1. **Response Caching System**:
   - 24-hour TTL cache for OpenAI API responses
   - MD5 hash-based cache keys (query + location context)
   - Automatic cleanup every 50 entries to prevent memory bloat
   - Persists across Streamlit reruns via @st.cache_resource
   - Expected impact: 40-60% reduction in duplicate OpenAI calls

2. **Resource Protection Re-enabled**:
   - Rate limiting: 15 requests/minute, 100 requests/hour per session
   - Query length limit: 1000 characters maximum
   - Complexity scoring blocks resource-intensive requests (multi-day itineraries, large groups)
   - Response truncation at 2000 characters with premium upsell
   - Expected impact: 30-40% reduction in compute-intensive queries

3. **Database Query Optimization**:
   - Added index on users.verification_token (filtered, non-null)
   - Added index on subscriptions.user_id
   - Added index on subscriptions.stripe_subscription_id (filtered, non-null)
   - Added index on user_sessions.user_id
   - Expected impact: 20-30% faster auth/subscription queries

### Alternative Deployment Options
- **Current**: Autoscale ($1/month + $3.20/million compute units + $1.20/million requests)
- **Alternative**: Reserved VM Shared Small ($10/month fixed, predictable costs)
- **Recommendation**: Monitor costs for 1 week with optimizations, then consider Reserved VM if costs remain high

### Monitoring Recommendations
- Track cache hit rate via console logs: `[CACHE HIT]` vs `[CACHE MISS]`
- Monitor complexity blocks: look for resource protection rejection messages
- Review autoscale compute units after 1 week to measure improvement
- Expected compute reduction: 50-70% based on caching + rate limiting + truncation