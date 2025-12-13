### Story Title
AI Arogya Sahayak - Hospital Finder

### User Story
As a Senior Citizen (70+) or their caregiver,
I want to find the nearest empaneled hospital by providing my city/pincode,
So that I can easily locate medical facilities covered by the health schemes.

### Story Context
**Existing System Integration:**
- Integrates with: WhatsApp Business API/Cloud API
- Technology: WhatsApp platform for user interaction, Geo-location/Database for hospital data.
- Follows pattern: Request for user input (city/pincode) followed by information delivery.
- Touch points: Main menu option for "Hospital Finder".

### Acceptance Criteria
**Functional Requirements:**
1. The bot offers "Hospital Finder" as a main menu option.
2. Upon selection, the bot asks for the user's current city or pincode.
3. The bot processes the provided city/pincode.
4. The bot returns the name, address, and a large, bold phone number of the nearest empaneled hospital.
5. If no hospital is found for the given location, the bot informs the user and suggests alternatives (e.g., providing a broader search or the helpline number).

**Integration Requirements:**
1. Seamless integration with WhatsApp Business API for receiving text input.
2. Access to a comprehensive, up-to-date database of empaneled hospitals.

**Quality Requirements:**
1. Change is covered by appropriate tests.
2. Documentation is updated if needed.
3. No regression in existing functionality verified.
4. Hospital information is accurate and current.

### Technical Notes
- **Integration Approach:** Utilize WhatsApp for input/output. Implement a backend service to query a hospital database based on geo-location (city/pincode).
- **Existing Pattern Reference:** Follow the "Hospital and Contact Support" section in the Problem Statement.
- **Key Constraints:** Accuracy and freshness of hospital data. Geo-location capabilities.

### Definition of Done
- [x] Functional requirements met
- [x] Integration requirements verified
- [x] Existing functionality regression tested
- [x] Code follows existing patterns and standards
- [x] Tests pass (existing and new)
- [x] Documentation updated if applicable

### Risk and Compatibility Check
**Minimal Risk Assessment:**
- **Primary Risk:** Providing incorrect or outdated hospital information, leading to inconvenience or even danger for users.
- **Mitigation:** Regular updates of the hospital database, clear disclaimer about information being subject to change.
- **Rollback:** Disable hospital finder feature, revert to providing general helpline.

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
- [x] No design or architecture work required (database integration).

**Clarity Check:**
- [x] Story requirements are unambiguous.
- [x] Integration points are clearly specified.
- [x] Success criteria are testable.
- [x] Rollback approach is simple.
