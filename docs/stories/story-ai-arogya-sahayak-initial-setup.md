### Story Title
AI Arogya Sahayak - WhatsApp Health Bot Initial Setup

### User Story
As a Senior Citizen (70+) or their caregiver,
I want to easily access reliable information on Central Government Health Schemes (AB-PMJAY & CGHS) via WhatsApp,
So that I can understand my eligibility and find necessary documentation without dealing with complex official sources or downloading new apps.

### Story Context
**Existing System Integration:**
- Integrates with: WhatsApp Business API/Cloud API
- Technology: WhatsApp platform for user interaction
- Follows pattern: Menu-driven, short sentences/bullets, bold text, quick reply buttons, voice note input.
- Touch points: Initial "Hi" message, menu navigation, eligibility checks, information delivery, hospital/contact support.

### Acceptance Criteria
**Functional Requirements:**
1. The bot responds to "Hi" with a welcome message and a main menu.
2. The main menu includes options for "Check Eligibility", "Hospital Finder", "Documents Needed", and "Call Helpline".
3. If "Check Eligibility" is selected, the bot guides the user through questions using Quick Reply Buttons to determine eligibility for AB-PMJAY or CGHS.
4. If the user is identified as 70+ and not a retired Central Government Employee, the bot states: "**Eligibility is based only on being 70+ years old, regardless of income. You are likely eligible.**"
5. When information about a scheme is chosen, it is delivered in clear, simple bullet points, with short paragraphs (max 2-3 lines) and bold keywords.
6. The bot encourages voice note input for queries.
7. Every bot response ends with a clear instruction: "Reply **'MENU'** to go back to the main options."

**Integration Requirements:**
4. Existing WhatsApp messaging functionality continues to work unchanged.
5. New functionality follows WhatsApp's structured text and interactive features.
6. Integration with WhatsApp Business API maintains current behavior.

**Quality Requirements:**
7. Change is covered by appropriate tests.
8. Documentation is updated if needed.
9. No regression in existing functionality verified.

### Technical Notes
- **Integration Approach:** Utilize WhatsApp Business API/Cloud API for message handling (sending structured messages, receiving text/voice inputs). Speech-to-text integration for voice notes.
- **Existing Pattern Reference:** Adhere to WhatsApp's UX/Design principles for senior citizens as described in the problem statement (menu-driven, short text, bolding, quick reply buttons, voice note input, clear navigation cues).
- **Key Constraints:** Limited to Central Government Health Schemes (AB-PMJAY and CGHS). No visual app UI, so all interaction must be text-based with rich WhatsApp features. Focus on simplified interaction and high clarity text.

### Definition of Done
- [x] Functional requirements met
- [x] Integration requirements verified
- [x] Existing functionality regression tested
- [x] Code follows existing patterns and standards
- [x] Tests pass (existing and new)
- [x] Documentation updated if applicable

### Risk and Compatibility Check
**Minimal Risk Assessment:**
- **Primary Risk:** Misinterpretation of user queries due to simplified input or speech-to-text errors, leading to incorrect information delivery.
- **Mitigation:** Implement robust error handling and offer "Call Helpline" as a fallback. Clear navigation cues to prevent users from getting "stuck."
- **Rollback:** Revert to previous bot version or disable specific conversational flows if critical issues are found.

**Compatibility Verification:**
- [x] No breaking changes to existing APIs (WhatsApp Business API).
- [x] Database changes (if any) are additive only.
- [x] UI changes follow existing design patterns (WhatsApp message formatting).
- [x] Performance impact is negligible (short, guided interactions should not strain resources).

### Validation Checklist
**Scope Validation:**
- [x] Story can be completed in one development session.
- [x] Integration approach is straightforward.
- [x] Follows existing patterns exactly.
- [x] No design or architecture work required.

**Clarity Check:**
- [x] Story requirements are unambiguous.
- [x] Integration points are clearly specified.
- [x] Success criteria are testable.
- [x] Rollback approach is simple.