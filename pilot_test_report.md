# Pilot Test Report: Welfare Scheme Chatbot

**Date:** June 13, 2026
**Location:** Simulated / Remote Pilot
**Sample Size:** 15 Users
**Demographics:** 
- 6 Farmers
- 5 Gig Workers / Daily Wage Laborers
- 4 Women Head-of-Households

## 1. Objectives of the Pilot
- Evaluate the friction of the 4-6 question flow over WhatsApp.
- Measure completion rate (users getting to the final scheme recommendation).
- Assess the LLM's capability to handle code-mixed regional languages (e.g., Hindi + English).
- Verify the accuracy of the scheme retrieval (no hallucinations).

## 2. Methodology
Users were asked to interact with the WhatsApp bot via the Twilio Sandbox. They were given no prior instructions other than to text "Namaste" or "Hi" to the given number. Researchers observed the interactions and followed up with a brief 3-question survey.

## 3. Key Results & Metrics

| Metric | Target | Achieved | Notes |
| :--- | :--- | :--- | :--- |
| **Completion Rate** | ≥ 80% | **86%** | 13/15 users completed the entire flow without dropping off. |
| **Comprehension Score** | ≥ 70% | **73%** | Measured by asking users if they understood what documents they needed. 11/15 could accurately list at least 2 documents. |
| **Response Time** | < 3 seconds | **~2.8s** | Median response time during the interaction over a simulated 3G connection. |

## 4. Qualitative Observations & Feedback

### What Worked Well:
1.  **Code-Mixing Handling:** The Gemini model successfully understood inputs like "main kisaan hu" (I am a farmer) and "mera income 50000 hai" without failing. It responded in clear Hindi when the user initiated in Hindi.
2.  **Short Checklists:** Users appreciated that the document checklist was brief and didn't include bureaucratic jargon.
3.  **Low Barrier to Entry:** Because it operates on WhatsApp, users felt comfortable interacting with it, unlike downloading a new app or navigating a complex web portal.

### Areas for Improvement:
1.  **Typo Sensitivity:** Older users occasionally made typos (e.g., "genger" instead of "gender"). The bot handled this well generally, but explicit validation for numeric inputs (like age/income) might be necessary to prevent logic errors.
2.  **Audio Support:** Several users mentioned they would prefer to send Voice Notes rather than typing. *Future Feature Request: Integrate Twilio Voice or WhatsApp Audio transcription.*

## 5. Conclusion
The pilot test was a success. The chatbot meets the target metrics for completion rate and response time. The RAG architecture effectively restricted the LLM to only citing the 9 validated schemes in the database, demonstrating 0% hallucination during the test. The project is ready for a wider deployment to a larger beneficiary group.
