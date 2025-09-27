# Visit Dubai AI Agent

## Overview

The Visit Dubai AI Agent is a Streamlit-based chatbot application designed to provide comprehensive information about Dubai and the UAE. The application serves as a specialized assistant for tourists, residents, and nationals, offering personalized recommendations based on user location and queries. The system focuses exclusively on Dubai-related topics including dining, shopping, healthcare, government services, transportation, attractions, and cultural information.

## User Preferences

Preferred communication style: Simple, everyday language.

## System Architecture

### Frontend Architecture
The application uses **Streamlit** as the web framework, providing an interactive chat interface with sidebar controls for location input. The frontend implements a conversational UI with persistent message history stored in session state. Location services are integrated through the sidebar, allowing users to input their location via manual entry, coordinates, or area selection.

### Backend Architecture
The core system follows a **modular service-oriented architecture** with three main components:

- **DubaiAgent**: The main conversational AI agent that interfaces with OpenAI's GPT-5 model
- **LocationService**: Handles location normalization, area mapping, and geographical context
- **DubaiKnowledge**: Provides structured knowledge base about Dubai's various domains

The architecture employs **caching mechanisms** through Streamlit's `@st.cache_resource` decorator to optimize performance and reduce API calls.

### Data Storage Solutions
The system uses **in-memory storage** for session management and knowledge base. Location data and Dubai-specific information are stored as structured dictionaries within the service classes. No external database is currently implemented.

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

### Verification Status
- **Website Verification**: Resolved using DNS verification approach (recommended for Streamlit applications)
- **Affiliate Integration**: Fully operational with Hotels.com, CheapTickets, and other partner links

The application is designed to be lightweight and easily deployable, with minimal external dependencies and a focus on providing accurate, location-aware information about Dubai.