from rag_engine import SchemeRAG

class ChatbotManager:
    def __init__(self):
        self.rag = None # Initialize lazily to avoid loading FAISS unnecessarily if not used
        # In-memory session store: session_id -> { state, data, language }
        self.sessions = {}
        
        self.questions = [
            {"key": "language", "text": "Welcome! Please reply with your preferred language (e.g., English, Hindi, Tamil). / नमस्ते! कृपया अपनी पसंदीदा भाषा चुनें (जैसे, हिंदी, अंग्रेजी)।"},
            {"key": "age", "text": "What is your age? / आपकी उम्र क्या है?"},
            {"key": "gender", "text": "What is your gender? (Male/Female/Other) / आपका लिंग क्या है? (पुरुष/महिला/अन्य)"},
            {"key": "occupation", "text": "What is your occupation? (e.g., Farmer, Student, Unemployed, Street Vendor) / आपका व्यवसाय क्या है? (जैसे, किसान, छात्र, बेरोजगार, रेहड़ी-पटरी वाले)"},
            {"key": "income", "text": "What is your approximate annual family income? / आपके परिवार की अनुमानित वार्षिक आय क्या है?"}
        ]

    def _get_rag(self):
        if self.rag is None:
            self.rag = SchemeRAG()
        return self.rag

    def get_response(self, session_id, user_message):
        if session_id not in self.sessions:
            self.sessions[session_id] = {"step": 0, "data": {}}
        
        session = self.sessions[session_id]
        step = session["step"]
        
        # If we are waiting for an answer to a question
        if step > 0 and step <= len(self.questions):
            prev_q_key = self.questions[step - 1]["key"]
            session["data"][prev_q_key] = user_message.strip()

        # If we still have questions to ask
        if step < len(self.questions):
            next_q = self.questions[step]["text"]
            session["step"] += 1
            return next_q
        
        # All questions asked, generate final profile and query RAG
        if step == len(self.questions):
            session["step"] += 1 # Move to finished state
            
            profile = session["data"]
            profile_text = f"User Profile:\n- Language Preference: {profile.get('language', 'English')}\n- Age: {profile.get('age', 'Unknown')}\n- Gender: {profile.get('gender', 'Unknown')}\n- Occupation: {profile.get('occupation', 'Unknown')}\n- Income: {profile.get('income', 'Unknown')}\n\nPlease recommend suitable schemes for this user and list the required documents in their preferred language."
            
            try:
                rag = self._get_rag()
                answer = rag.query(profile_text)
                return answer
            except Exception as e:
                return f"Sorry, I encountered an error while looking up schemes: {str(e)}"
        
        # If user messages after the flow is complete, reset or allow free follow-up
        # For simplicity, we just pass the query directly to RAG with the user's profile context.
        profile = session["data"]
        followup_context = f"User Profile: Age {profile.get('age')}, Gender {profile.get('gender')}, Occupation {profile.get('occupation')}. Preferred Language: {profile.get('language')}.\nUser asks: {user_message}"
        try:
            rag = self._get_rag()
            answer = rag.query(followup_context)
            return answer
        except Exception as e:
            return "Sorry, I cannot process that right now."
