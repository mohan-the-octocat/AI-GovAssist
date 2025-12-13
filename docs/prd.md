# Product Requirements Document (PRD)

## Goals and Background Context

### Goals
- Establish AI Arogya Sahayak as the primary trusted channel for Senior Citizen scheme information.
- Scale user base to 10,000 active users within 6 months.
- Achieve a < 10% "drop-off" rate during eligibility checks.
- Increase the utility and "stickiness" of the bot for seniors by expanding scheme coverage.
- Address critical accessibility and connectivity pain points through audio features.

### Background Context
The AI Arogya Sahayak (WhatsApp Health Bot) aims to bridge a significant accessibility gap for Senior Citizens (70+) struggling to navigate complex government health schemes like AB-PMJAY and CGHS. Existing solutions are often digital and difficult for this demographic to use, compounded by fears of cybercrime. This PRD details the requirements for a WhatsApp-first bot that delivers crucial information through a familiar, trusted, and senior-friendly interface, expanding its scope to also cover financial security, life insurance, and mobility assistance, thereby providing a holistic digital companion.

### Change Log
| Date         | Version | Description         | Author |
| :----------- | :------ | :------------------ | :----- |
| 2025-12-11   | 1.0     | Initial draft based on Project Brief and Brainstorming Results | John (PM) |

## Requirements

### Functional
1.  **FR1:** The bot shall respond to an initial "Hi" message with a welcome message and a main menu.
2.  **FR2:** The bot shall provide a clear, numbered list of options for main navigation.
3.  **FR3:** The bot shall allow users to select menu options by replying with a single number.
4.  **FR4:** The bot shall process numerical input and navigate to the corresponding conversational flow.
5.  **FR5:** The bot shall guide users through eligibility checks for AB-PMJAY (70+ expansion) and CGHS using Quick Reply Buttons.
6.  **FR6:** The bot shall provide CGHS contact information/links if the user is a retired Central Government Employee.
7.  **FR7:** The bot shall state that "Eligibility is based only on being 70+ years old, regardless of income. You are likely eligible." if the user is 70+ and not a retired CG employee.
8.  **FR8:** The bot shall deliver scheme information in clear, simple bullet points (max 2-3 lines) with bold keywords.
9.  **FR9:** The bot shall offer navigation options for "Financial Security," "Health & Life Insurance," and "Mobility/Home Healthcare Assistance" schemes.
10. **FR10:** The bot shall provide concise overviews for selected expanded schemes, including benefits, eligibility highlights, and links to official sources.
11. **FR11:** The bot shall encourage and accept user queries via voice notes.
12. **FR12:** The bot shall transcribe user voice messages into text using Speech-to-Text technology.
13. **FR13:** The bot shall generate text-based responses based on transcribed voice inputs.
14. **FR14:** The bot shall offer a user option to switch to "Audio-Only Output Mode."
15. **FR15:** In "Audio-Only Output Mode," the bot shall deliver all responses as audio messages using a natural-sounding Text-to-Speech voice.
16. **FR16:** The bot shall display a "Verified by [Government Seal/Name]" badge image in the welcome message.
17. **FR17:** The bot shall display a persistent footer "100% Secure. We never ask for OTPs." in key conversational flows.
18. **FR18:** The bot shall offer "Hospital Finder" as a main menu option.
19. **FR19:** The bot shall ask for the user's city or pincode for hospital lookup.
20. **FR20:** The bot shall return the name, address, and a large, bold phone number of the nearest empaneled hospital based on the provided location.
21. **FR21:** The bot shall provide appropriate feedback if no hospital is found for the given location.

### Non Functional
1.  **NFR1:** Responses must generate within <3 seconds to prevent user anxiety.
2.  **NFR2:** The Speech-to-Text (STT) service shall achieve at least 80% accuracy for Indian English accents.
3.  **NFR3:** The Text-to-Speech (TTS) voice shall be clear and easily understandable for senior citizens.
4.  **NFR4:** The bot shall adhere to WhatsApp's structured text and interactive feature guidelines.
5.  **NFR5:** Content for all schemes must be accurate, up-to-date, and presented in a simplified manner.
6.  **NFR6:** The system must ensure user data privacy and compliance with relevant regulations.
7.  **NFR7:** All new features must be covered by appropriate automated tests.
8.  **NFR8:** The bot's content delivery must be optimized for patchy network conditions (low data usage).
9.  **NFR9:** The bot's UX design shall compensate for diminished vision and reduced dexterity.

## User Interface Design Goals

### Overall UX Vision
The overall UX vision is to create a digital companion that feels intuitive, safe, and empowering for senior citizens. Interactions should be minimal, highly guided, and provide immediate value, fostering trust and reducing technology anxiety. The experience should emulate a helpful, patient human assistant.

### Key Interaction Paradigms
-   **Menu-Driven:** Primary navigation via numbered lists.
-   **Quick Reply Buttons:** For binary choices and simple selections.
-   **Voice-First:** Encouraging voice input and offering audio output.
-   **Bite-Sized Information:** Delivering complex data in easily digestible chunks.
-   **Persistent Trust Signals:** Visual and textual cues to reassure users.

### Core Screens and Views
-   "Welcome Message & Main Menu"
-   "Eligibility Check Flow (Health Schemes)"
-   "Information Delivery (various schemes)"
-   "Hospital Finder (Input & Results)"
-   "Voice Input Confirmation/Response"
-   "Audio-Only Mode Toggle/Confirmation"

### Accessibility: WCAG AA

### Branding
The bot should incorporate official government branding elements where appropriate, ensuring a professional and trustworthy appearance. Simplicity and clarity are paramount, avoiding cluttered visuals.

### Target Device and Platforms: Mobile Only (WhatsApp)

## Technical Assumptions

### Repository Structure: Monorepo

### Service Architecture
Microservices for core functionalities (e.g., NLP/AI, Scheme Data Retrieval, STT/TTS integration, WhatsApp API Gateway). This allows for scalability and independent development/deployment of components.

### Testing Requirements
Full Testing Pyramid: Unit, Integration, and End-to-End (E2E) tests. Critical flows (e.g., eligibility check, hospital finder) require robust E2E tests to ensure user experience. Manual testing convenience methods for key conversational paths will be needed.

### Additional Technical Assumptions and Requests
-   WhatsApp Business API will provide sufficient flexibility for the required UX elements (quick reply buttons, audio messages, rich text).
-   A robust, performant, and cost-effective Speech-to-Text and Text-to-Speech service with strong support for Indian accents is available.
-   A curated and up-to-date database of government schemes and empaneled hospitals is accessible for RAG (Retrieval Augmented Generation).
-   Backend technologies (Python/Node.js) are chosen to optimize for AI/NLP workloads and integration with third-party APIs.
-   Security measures for data handling and API access are paramount to maintain user trust.

## Epic List

1.  **Epic 1: Foundational Bot & Core Health Schemes:** Establish basic bot infrastructure, implement menu-driven navigation, and deliver eligibility checks/information for AB-PMJAY and CGHS.
2.  **Epic 2: Accessibility & Trust Enhancement:** Integrate Voice Note Input, Audio-Only Output, and critical Trust Indicators, improving usability and user confidence.
3.  **Epic 3: Expanded Scheme Coverage & Utilities:** Introduce information modules for Financial Security, Health & Life Insurance, Mobility/Home Healthcare, and the Hospital Finder.

## Epic 1 Foundational Bot & Core Health Schemes

**Goal:** Establish basic bot infrastructure, implement menu-driven navigation, and deliver eligibility checks/information for AB-PMJAY and CGHS. This epic ensures the bot is functional and addresses the primary health-related problem statement.

### Story 1.1 Bot Initialization & Welcome
As a new user,
I want to send "Hi" and receive a welcome message with a main menu,
so that I can understand the bot's purpose and start my interaction.

#### Acceptance Criteria
1.  1: Upon receiving "Hi" or similar greeting, the bot responds with a predefined welcome message.
2.  2: The welcome message clearly states the bot's purpose (AI Arogya Sahayak).
3.  3: The welcome message includes a main menu presented as a numbered list of options.
4.  4: The main menu options include "Check Eligibility", "Hospital Finder", "Documents Needed", and "Call Helpline".

### Story 1.2 Menu-Driven Navigation
As a Senior Citizen (70+) or their caregiver,
I want to navigate the bot using numbered menu options,
So that I can easily select my query without extensive typing or confusion.

#### Acceptance Criteria
1.  1: The bot presents a clear, numbered list of options for navigation.
2.  2: The user can reply with a single number (e.g., "1", "2") to select an option.
3.  3: The bot processes the numerical input and navigates to the corresponding flow.
4.  4: If invalid input is provided, the bot prompts the user to select from the available numbered options.

### Story 1.3 Health Scheme Module (AB-PMJAY & CGHS)
As a Senior Citizen (70+) or their caregiver,
I want to check eligibility and get information for Ayushman Bharat - PM-JAY and CGHS,
So that I can understand my benefits and access government health services.

#### Acceptance Criteria
1.  1: The bot offers "Check Eligibility" as a main menu option.
2.  2: Upon selection, the bot asks if the user is a retired Central Government Employee using Quick Reply Buttons.
3.  3: If "Yes", the bot provides CGHS contact information/links.
4.  4: If "No", the bot asks if the user is 70 years or older using Quick Reply Buttons.
5.  5: If "Yes" to 70+, the bot states: "Eligibility is based only on being 70+ years old, regardless of income. You are likely eligible."
6.  6: When a scheme is chosen, information is delivered in clear, simple bullet points (max 2-3 lines) with bold keywords.

## Epic 2 Accessibility & Trust Enhancement

**Goal:** Integrate Voice Note Input, Audio-Only Output, and critical Trust Indicators, improving usability and user confidence, especially for seniors with physical or technological barriers.

### Story 2.1 Voice Note Input
As a Senior Citizen (70+) with difficulty typing,
I want to send a voice note with my query to the bot,
So that I can ask my questions easily and receive a text-based response without needing to type.

#### Acceptance Criteria
1.  1: The bot clearly encourages users to send a voice note for their query.
2.  2: The bot can receive and process standard WhatsApp voice messages.
3.  3: The bot transcribes the voice message into text using Speech-to-Text technology.
4.  4: The bot generates a relevant response based on the transcribed text.
5.  5: The bot handles short voice messages (up to 30 seconds) effectively.

### Story 2.2 Audio-Only Output Mode
As a Senior Citizen (70+) with diminishing vision or on a patchy network,
I want to receive the bot's responses as audio messages (voice notes),
So that I can easily understand the information without having to read text or struggle with network issues.

#### Acceptance Criteria
1.  1: The bot offers an option for the user to switch to "Audio-Only Output Mode".
2.  2: In "Audio-Only Output Mode", all bot responses are delivered as clear, concise audio messages.
3.  3: The audio messages use a natural-sounding Text-to-Speech (TTS) voice.
4.  4: The bot can detect low bandwidth and proactively suggest switching to "Audio-Only Output Mode".
5.  5: The audio message content accurately reflects the text equivalent.

### Story 2.3 Trust Indicators (Verified Badge & No OTP Footer)
As a Senior Citizen (70+) wary of online scams,
I want to see clear visual and textual indicators that the bot is official and safe,
So that I feel confident interacting with it and providing necessary information.

#### Acceptance Criteria
1.  1: The bot's welcome message includes a prominent "Verified by [Government Seal/Name]" badge image.
2.  2: A persistent footer containing the text "100% Secure. We never ask for OTPs." is displayed in key conversational flows.
3.  3: The "No OTP" message is clear, unambiguous, and easily readable.
4.  4: The verified badge image is of high quality and clearly represents official government endorsement.

## Epic 3 Expanded Scheme Coverage & Utilities

**Goal:** Introduce information modules for Financial Security, Health & Life Insurance, Mobility/Home Healthcare, and the Hospital Finder, making the bot a more comprehensive resource for seniors.

### Story 3.1 Expanded Scheme Module (Finance, Insurance, Mobility)
As a Senior Citizen (70+) or their caregiver,
I want to get basic information on Central Government Old Age Pensions, Life Insurance, and Mobility/Home Care schemes,
So that I can understand the available government support beyond health services.

#### Acceptance Criteria
1.  1: The bot offers navigation options for "Financial Security" (Old Age Pensions), "Health & Life Insurance" (other Central Govt. schemes), and "Mobility/Home Healthcare Assistance".
2.  2: Upon selection of any of these options, the bot provides a concise overview of the relevant schemes.
3.  3: Information for each scheme is delivered in clear, simple bullet points (max 2-3 lines) with bold keywords.
4.  4: The information includes key benefits, eligibility criteria highlights, and how to find more detailed information or apply (e.g., links to official government pages).

### Story 3.2 Hospital Finder
As a Senior Citizen (70+) or their caregiver,
I want to find the nearest empaneled hospital by providing my city/pincode,
So that I can easily locate medical facilities covered by the health schemes.

#### Acceptance Criteria
1.  1: The bot offers "Hospital Finder" as a main menu option.
2.  2: Upon selection, the bot asks for the user's current city or pincode.
3.  3: The bot processes the provided city/pincode.
4.  4: The bot returns the name, address, and a large, bold phone number of the nearest empaneled hospital based on the provided location.
5.  5: If no hospital is found for the given location, the bot informs the user and suggests alternatives.

## Checklist Results Report

## Next Steps

### UX Expert Prompt
"Review the AI Arogya Sahayak PRD at `docs/prd.md`. Focus on the 'User Interface Design Goals' section and the user stories. Provide feedback and identify any areas requiring further UX exploration or design decisions. Specifically, consider how the 'Bite-Sized Content Delivery' and 'Audio-Only Output Mode' can be best implemented from a UX perspective. Also, based on the identified user pain points, suggest any additional UX considerations for seniors."

### Architect Prompt
"Review the AI Arogya Sahayak PRD at `docs/prd.md`. Focus on the 'Technical Assumptions' section, 'Non-Functional Requirements', and the 'Epic List' with their stories. Your task is to start the architecture process, detailing the high-level system design, technology choices, and potential challenges. Pay close attention to the STT/TTS integration, RAG for scheme data, and WhatsApp API integration, ensuring the chosen architecture supports the accessibility and trust goals outlined in the PRD. Propose an initial architecture document structure and key components."
