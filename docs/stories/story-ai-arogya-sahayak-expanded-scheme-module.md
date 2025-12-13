### Story Title
AI Arogya Sahayak - Expanded Scheme Module (Finance, Insurance, Mobility)

### User Story
As a Senior Citizen (70+) or their caregiver,
I want to get basic information on Central Government Old Age Pensions, Life Insurance, and Mobility/Home Care schemes,
So that I can understand the available government support beyond health services.

### Story Context
**Existing System Integration:**
- Integrates with: WhatsApp Business API/Cloud API
- Technology: WhatsApp platform for user interaction, AI for conversational flow.
- Follows pattern: Information delivery in short, clear messages.
- Touch points: New main menu options for these categories, or sub-menus within a broader "Other Schemes" option.

### Acceptance Criteria
**Functional Requirements:**
1. The bot offers navigation options for "Financial Security" (Old Age Pensions), "Health & Life Insurance" (other Central Govt. schemes), and "Mobility/Home Healthcare Assistance".
2. Upon selection of any of these options, the bot provides a concise overview of the relevant schemes.
3. Information for each scheme is delivered in clear, simple bullet points (max 2-3 lines) with bold keywords.
4. The information includes key benefits, eligibility criteria highlights, and how to find more detailed information or apply (e.g., links to official government pages).

**Integration Requirements:**
1. Existing WhatsApp messaging functionality continues to work unchanged.
2. New functionality follows WhatsApp's structured text and interactive features.

**Quality Requirements:**
1. Change is covered by appropriate tests.
2. Documentation is updated if needed.
3. No regression in existing functionality verified.

### Technical Notes
- **Integration Approach:** Utilize AI to retrieve and summarize relevant scheme information from a curated knowledge base. Focus on "bite-sized" content delivery.
- **Existing Pattern Reference:** Adhere to the information delivery principles established for health schemes.
- **Key Constraints:** Information must be accurate, simplified, and strictly limited to Central Government schemes initially.

### Definition of Done
- [x] Functional requirements met
- [x] Integration requirements verified
- [x] Existing functionality regression tested
- [x] Code follows existing patterns and standards
- [x] Tests pass (existing and new)
- [x] Documentation updated if applicable

### Risk and Compatibility Check
**Minimal Risk Assessment:**
- **Primary Risk:** Providing outdated or incorrect information for a wide range of schemes.
- **Mitigation:** Establish a rigorous content update process and clear disclaimers.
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
