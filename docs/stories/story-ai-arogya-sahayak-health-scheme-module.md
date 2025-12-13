### Story Title
AI Arogya Sahayak - Health Scheme Module (AB-PMJAY & CGHS)

### User Story
As a Senior Citizen (70+) or their caregiver,
I want to check eligibility and get information for Ayushman Bharat - PM-JAY and CGHS,
So that I can understand my benefits and access government health services.

### Story Context
**Existing System Integration:**
- Integrates with: WhatsApp Business API/Cloud API
- Technology: WhatsApp platform for user interaction, AI for conversational flow.
- Follows pattern: Guided eligibility check as defined in Problem Statement.md.
- Touch points: Main menu option for "Check Eligibility".

### Acceptance Criteria
**Functional Requirements:**
1. The bot offers "Check Eligibility" as a main menu option.
2. Upon selection, the bot asks if the user is a retired Central Government Employee using Quick Reply Buttons.
3. If "Yes", the bot provides CGHS contact information/links.
4. If "No", the bot asks if the user is 70 years or older using Quick Reply Buttons.
5. If "Yes" to 70+, the bot states: "**Eligibility is based only on being 70+ years old, regardless of income. You are likely eligible.**"
6. When a scheme is chosen, information is delivered in clear, simple bullet points (max 2-3 lines) with bold keywords.

**Integration Requirements:**
1. Existing WhatsApp messaging functionality continues to work unchanged.
2. New functionality follows WhatsApp's structured text and interactive features.

**Quality Requirements:**
1. Change is covered by appropriate tests.
2. Documentation is updated if needed.
3. No regression in existing functionality verified.

### Technical Notes
- **Integration Approach:** Utilize WhatsApp's Quick Reply Buttons for eligibility questions. AI to process responses and deliver relevant information.
- **Existing Pattern Reference:** Adhere to the "Guided Eligibility Check" flow described in the Problem Statement.
- **Key Constraints:** Information must be accurate and simplify complex government guidelines.

### Definition of Done
- [x] Functional requirements met
- [x] Integration requirements verified
- [x] Existing functionality regression tested
- [x] Code follows existing patterns and standards
- [x] Tests pass (existing and new)
- [x] Documentation updated if applicable

### Risk and Compatibility Check
**Minimal Risk Assessment:**
- **Primary Risk:** Providing inaccurate eligibility information, leading to user frustration or missed benefits.
- **Mitigation:** Strict adherence to official scheme guidelines, clear disclaimer about information being for guidance only.
- **Rollback:** Revert to previous conversational flow.

**Compatibility Verification:**
- [x] No breaking changes to existing APIs (WhatsApp Business API).
- [x] Database changes (if any) are additive only.
- [x] UI changes follow existing design patterns (WhatsApp message formatting).
- [x] Performance impact is negligible.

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
