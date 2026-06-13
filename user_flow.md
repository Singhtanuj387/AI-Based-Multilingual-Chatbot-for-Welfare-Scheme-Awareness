# Chatbot User Flow

This document illustrates the conversational flow for three distinct personas: a Farmer, a Gig Worker, and a Woman Head-of-Household.

## Core Interaction Flow (Common)

```mermaid
graph TD
    A[User Sends Message via WhatsApp] --> B[Bot: Asks for Language Preference]
    B --> C[User Replies]
    C --> D[Bot: Asks for Age]
    D --> E[User Replies]
    E --> F[Bot: Asks for Gender]
    F --> G[User Replies]
    G --> H[Bot: Asks for Occupation]
    H --> I[User Replies]
    I --> J[Bot: Asks for Annual Income]
    J --> K[User Replies]
    K --> L[Bot Engine: Profiles User & Queries Scheme Database via RAG]
    L --> M[Bot: Returns Tailored Scheme Suggestions & Document Checklists in User's Language]
    M --> N[User Asks Follow-up Questions]
    N --> O[Bot: Answers Questions based on Retrieved Context]
```

## Persona 1: Farmer (e.g., Male, 45, Low Income)

```mermaid
sequenceDiagram
    participant User (Farmer)
    participant Chatbot
    User (Farmer)->>Chatbot: Namaste
    Chatbot->>User (Farmer): Welcome! Please reply with your preferred language...
    User (Farmer)->>Chatbot: Hindi
    Chatbot->>User (Farmer): आपकी उम्र क्या है? (What is your age?)
    User (Farmer)->>Chatbot: 45
    Chatbot->>User (Farmer): आपका लिंग क्या है? (What is your gender?)
    User (Farmer)->>Chatbot: पुरुष (Male)
    Chatbot->>User (Farmer): आपका व्यवसाय क्या है? (What is your occupation?)
    User (Farmer)->>Chatbot: किसान (Farmer)
    Chatbot->>User (Farmer): आपके परिवार की अनुमानित वार्षिक आय क्या है? (Annual income?)
    User (Farmer)->>Chatbot: 40000
    Chatbot->>User (Farmer): आप PM-KISAN और Ayushman Bharat (PM-JAY) के लिए पात्र हो सकते हैं।
    Chatbot->>User (Farmer): आवश्यक दस्तावेज: आधार कार्ड, बैंक पासबुक, खतौनी/खसरा।
```

## Persona 2: Gig Worker (e.g., Male, 28, Street Vendor)

```mermaid
sequenceDiagram
    participant User (Gig Worker)
    participant Chatbot
    User (Gig Worker)->>Chatbot: Hi
    Chatbot->>User (Gig Worker): Welcome! Please reply with your preferred language...
    User (Gig Worker)->>Chatbot: English
    Chatbot->>User (Gig Worker): What is your age?
    User (Gig Worker)->>Chatbot: 28
    Chatbot->>User (Gig Worker): What is your gender?
    User (Gig Worker)->>Chatbot: Male
    Chatbot->>User (Gig Worker): What is your occupation?
    User (Gig Worker)->>Chatbot: Street Vendor
    Chatbot->>User (Gig Worker): What is your approximate annual family income?
    User (Gig Worker)->>Chatbot: 80000
    Chatbot->>User (Gig Worker): You may be eligible for PM SVANidhi and Ayushman Bharat.
    Chatbot->>User (Gig Worker): Required Documents: Aadhaar Card, Voter ID, Certificate of Vending.
```

## Persona 3: Woman Head-of-Household (e.g., Female, 32, Pregnant)

```mermaid
sequenceDiagram
    participant User (Woman)
    participant Chatbot
    User (Woman)->>Chatbot: Hello
    Chatbot->>User (Woman): Welcome! Please reply with your preferred language...
    User (Woman)->>Chatbot: Hindi
    Chatbot->>User (Woman): आपकी उम्र क्या है?
    User (Woman)->>Chatbot: 32
    Chatbot->>User (Woman): आपका लिंग क्या है?
    User (Woman)->>Chatbot: महिला (Female)
    Chatbot->>User (Woman): आपका व्यवसाय क्या है?
    User (Woman)->>Chatbot: Housewife, pregnant (गर्भवती)
    Chatbot->>User (Woman): आपके परिवार की अनुमानित वार्षिक आय क्या है?
    User (Woman)->>Chatbot: 30000
    Chatbot->>User (Woman): आप PM Matru Vandana Yojana और PM Ujjwala Yojana के लिए पात्र हो सकती हैं।
    Chatbot->>User (Woman): आवश्यक दस्तावेज: आधार कार्ड, बैंक पासबुक, MCP कार्ड।
```
