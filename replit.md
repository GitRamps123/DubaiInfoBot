# Visit Dubai AI Agent

## Overview

The Visit Dubai AI Agent is a Streamlit-based chatbot application designed to provide comprehensive information about Dubai and the UAE. The application serves as a specialized assistant for tourists, residents, and nationals, offering personalized recommendations based on user location and queries. The system focuses exclusively on Dubai-related topics including dining, shopping, healthcare, government services, transportation, attractions, and cultural information.

## User Preferences

Preferred communication style: Simple, everyday language.

## System Architecture

### Frontend Architecture
The application uses a **hybrid architecture** combining a static landing page with a Streamlit web application:

- **Static Landing Page** (`/`): SEO-optimized HTML/CSS landing page served via Flask, featuring Dubai skyline theme, comprehensive feature descriptions, pricing information, and conversion-focused CTAs
- **Streamlit Application** (`/app`): Interactive chat interface with sidebar controls for location input, persistent message history stored in session state, and location services integration
- **Flask Proxy Server**: Routes traffic between static landing page and Streamlit app, handles static asset proxying for both applications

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
- **Meta Tags**: Comprehensive SEO meta tags, Open Graph tags for social media, Twitter Cards
- **Structured Data**: JSON-LD schema markup for better search engine understanding
- **Google Analytics Ready**: Placeholder for tracking code (user needs to add GA_MEASUREMENT_ID)
- **Dubai Keywords**: Optimized for "Dubai travel", "Dubai AI assistant", "Dubai trip planner" searches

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