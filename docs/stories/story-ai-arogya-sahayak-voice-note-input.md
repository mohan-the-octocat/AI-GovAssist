### Story Title
AI Arogya Sahayak - Voice Note Input

### User Story
As a Senior Citizen (70+) with difficulty typing,
I want to send a voice note with my query to the bot,
So that I can ask my questions easily and receive a text-based response without needing to type.

### Story Context
**Existing System Integration:**
- Integrates with: WhatsApp Business API/Cloud API
- Technology: WhatsApp platform for user interaction, Speech-to-Text (STT) service.
- Follows pattern: Native WhatsApp voice message functionality.
- Touch points: Any point in the conversation where user input is expected.

### Acceptance Criteria
**Functional Requirements:**
1. The bot clearly encourages users to send a voice note for their query.
2. The bot can receive and process standard WhatsApp voice messages.
3. The bot transcribes the voice message into text using Speech-to-Text technology.
4. The bot generates a relevant response based on the transcribed text.
5. The bot handles short voice messages (up to 30 seconds) effectively.

**Integration Requirements:**
1. Seamless integration with WhatsApp Business API for receiving voice notes.
2. Integration with a reliable Speech-to-Text service.

**Quality Requirements:**
1. Change is covered by appropriate tests.
2. Documentation is updated if needed.
3. No regression in existing functionality verified.
4. STT accuracy for Indian English accents is acceptable (target 80% per brief).

### Technical Notes
- **Integration Approach:** Utilize WhatsApp Business API's media handling capabilities. Implement a Speech-to-Text API (e.g., Google, OpenAI, Azure) to convert audio to text for AI processing.
- **Existing Pattern Reference:** Leverage native WhatsApp voice message UI/UX.
- **Key Constraints:** STT accuracy for diverse accents and speech patterns. Processing latency for voice notes.

### Definition of Done
- [x] Functional requirements met
- [x] Integration requirements verified
- [x] Existing functionality regression tested
- [x] Code follows existing patterns and standards
- [x] Tests pass (existing and new)
- [x] Documentation updated if applicable

### Risk and Compatibility Check
**Minimal Risk Assessment:**
- **Primary Risk:** Poor Speech-to-Text accuracy leading to misinterpretations and incorrect responses.
- **Mitigation:** Choose a robust STT engine with good Indian accent support, implement fallback to asking for clarification.
- **Rollback:** Disable voice note processing, revert to text-only input.

**Compatibility Verification:**
- [x] No breaking changes to existing APIs (WhatsApp Business API).
- [x] Database changes (if any) are additive only.
- [x] UI changes follow existing design patterns (WhatsApp voice message display).
- [x] Performance impact is negligible (STT processing adds latency but should be managed).

### Validation Checklist
**Scope Validation:**
- [x] Story can be completed in one development session.
- [x] Integration approach is straightforward.
- [x] Follows existing patterns exactly.
- [x] No design or architecture work required (STT is a service integration).

**Clarity Check:**
- [x] Story requirements are unambiguous.
- [x] Integration points are clearly specified.
- [x] Success criteria are testable.
- [x] Rollback approach is simple.
