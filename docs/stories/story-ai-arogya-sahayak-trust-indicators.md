### Story Title
AI Arogya Sahayak - Trust Indicators (Verified Badge & No OTP Footer)

### User Story
As a Senior Citizen (70+) wary of online scams,
I want to see clear visual and textual indicators that the bot is official and safe,
So that I feel confident interacting with it and providing necessary information.

### Story Context
**Existing System Integration:**
- Integrates with: WhatsApp Business API/Cloud API
- Technology: WhatsApp platform for displaying rich media and persistent text.
- Follows pattern: Standard WhatsApp message formatting, potentially profile-level branding.
- Touch points: Welcome message, persistent footer across multiple interactions.

### Acceptance Criteria
**Functional Requirements:**
1. The bot's welcome message includes a prominent "Verified by [Government Seal/Name]" badge image.
2. A persistent footer containing the text "100% Secure. We never ask for OTPs." is displayed in key conversational flows (e.g., eligibility check, information delivery).
3. The "No OTP" message is clear, unambiguous, and easily readable.
4. The verified badge image is of high quality and clearly represents official government endorsement.

**Integration Requirements:**
1. Seamless integration with WhatsApp Business API for sending images and formatted text.

**Quality Requirements:**
1. Change is covered by appropriate tests.
2. Documentation is updated if needed.
3. No regression in existing functionality verified.
4. Visuals are clear and instantly recognizable as official.

### Technical Notes
- **Integration Approach:** Utilize WhatsApp Business API for sending image attachments and rich text formatting (bolding). Explore options for persistent message elements if available, otherwise include in conversational flow.
- **Existing Pattern Reference:** Leverage common trust signals used in official digital communications.
- **Key Constraints:** Must comply with WhatsApp's content policies. Badge image must be legally obtained/created.

### Definition of Done
- [x] Functional requirements met
- [x] Integration requirements verified
- [x] Existing functionality regression tested
- [x] Code follows existing patterns and standards
- [x] Tests pass (existing and new)
- [x] Documentation updated if applicable

### Risk and Compatibility Check
**Minimal Risk Assessment:**
- **Primary Risk:** Misleading users if the badge or message is not fully understood, or if trust is broken by unexpected behavior.
- **Mitigation:** Clear, simple language; consistent application; rigorous internal review.
- **Rollback:** Remove badge image and footer text.

**Compatibility Verification:**
- [x] No breaking changes to existing APIs (WhatsApp Business API).
- [x] Database changes (if any) are additive only.
- [x] UI changes follow existing design patterns (WhatsApp message display).
- [x] Performance impact is negligible.

### Validation Checklist
**Scope Validation:**
- [x] Story can be completed in one development session.
- [x] Integration approach is straightforward.
- [x] Follows existing patterns exactly.
- [x] No design or architecture work required (uses existing WhatsApp features).

**Clarity Check:**
- [x] Story requirements are unambiguous.
- [x] Integration points are clearly specified.
- [x] Success criteria are testable.
- [x] Rollback approach is simple.
