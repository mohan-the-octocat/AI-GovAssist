# Project Brief: AI Arogya Sahayak (WhatsApp Health Bot)

## Executive Summary
**AI Arogya Sahayak** is a dedicated WhatsApp chatbot designed to empower Senior Citizens (70+) by providing reliable, easy-to-access information on critical government schemes, starting with health (AB-PMJAY, CGHS) and expanding to finance and mobility. It solves the problem of complex, inaccessible official information by delivering guidance through a familiar, trusted interface with features like voice input, simplified text, and audio-only modes. Our goal is to become the "one-stop digital companion" for senior citizens, bridging the digital divide with trust and accessibility.

## Problem Statement
Senior citizens (70+) face a dual challenge: they are the primary beneficiaries of complex government schemes like Ayushman Bharat (PM-JAY) and CGHS, yet they struggle most with the digital interfaces required to access them. Official portals are complex, apps require new learning curves, and vision/dexterity issues make standard mobile UIs difficult. Furthermore, a pervasive fear of cybercrime and "tech anxiety" prevents them from seeking help online. This results in millions of eligible seniors missing out on ₹5 Lakh health cover and other critical benefits simply due to an accessibility gap.

## Proposed Solution
We propose a **WhatsApp-first AI Chatbot** that eliminates the need for new app downloads. It leverages the platform seniors are most comfortable with.
**Core Approach:**
- **Zero Learning Curve:** Uses standard WhatsApp chat.
- **Senior-Centric UX:** "Bite-sized" text, bold formatting, and strictly menu-driven navigation.
- **Voice-First Design:** Encourages voice note queries and offers audio responses for low-literacy/vision users.
- **Trust Architecture:** Built-in "Verified" cues, "No OTP" promises, and social referral tools to combat anxiety.
- **Holistic Scope:** Expands beyond just health to include Old Age Pensions, Life Insurance, and Mobility support.

## Target Users

### Primary User Segment: The Senior Beneficiary (e.g., "Ramesh")
- **Profile:** 70+ years old, retired, living in Tier-2/3 cities.
- **Tech Proficiency:** Low to Moderate. Uses WhatsApp for family calls but avoids banking/complex apps.
- **Pain Points:** Shaky hands (trouble typing), diminishing vision (can't read long text), patchy internet, fear of online scams.
- **Goals:** Check eligibility for health schemes, find a nearby hospital, renew life certificates without hassle.

### Secondary User Segment: The Caregiver (Family/Gen-Z Grandchild)
- **Profile:** 20-45 years old, tech-savvy.
- **Pain Points:** Wants to help parents/grandparents but doesn't have time to navigate bureaucratic websites constantly.
- **Goals:** Quickly verify information for their elders and "set them up" with a tool they can use independently.

## Goals & Success Metrics

### Business Objectives
- Establish AI Arogya Sahayak as the primary trusted channel for Senior Citizen scheme information.
- Scale user base to 10,000 active users within 6 months.
- Achieve a < 10% "drop-off" rate during eligibility checks.

### User Success Metrics
- **Completion Rate:** % of users who successfully find their eligibility status.
- **Accessibility Score:** % of queries initiated via Voice Note (Target: >30%).
- **Trust Metric:** % of users who use the "Hospital Finder" or "Helpline" click-throughs.

### Key Performance Indicators (KPIs)
- **Daily Active Users (DAU):** Target 500+ in Month 3.
- **Referral Rate:** % of users sharing the bot via the "Share with Friend" feature.
- **Session Duration:** Optimal range (neither too short to be useless, nor too long to indicate confusion).

## MVP Scope

### Core Features (Must Have)
- **Menu-Driven Navigation:** Number-based inputs (1, 2, 3) to minimize typing.
- **Health Scheme Module:** Eligibility check & info for AB-PMJAY (70+) and CGHS.
- **Expanded Scheme Module:** Basic info for Old Age Pension, Life Insurance, and Mobility/Home Care.
- **Voice Note Input:** Ability to process user voice queries (Speech-to-Text).
- **Audio-Only Output Mode:** Option to receive responses as voice notes.
- **Trust Indicators:** "Verified" badge image, persistent "No OTP" footer text.
- **Hospital Finder:** Pincode-based lookup for empaneled hospitals.

### Out of Scope for MVP
- Live Agent Handoff (Human support).
- Direct application/submission for schemes (Information only for now).
- Complex personalized financial advice.
- Multi-lingual support beyond English (for MVP 1.0, though crucial for v1.1).

### MVP Success Criteria
- Bot successfully guides a user through the PM-JAY eligibility flow without errors.
- Audio inputs are correctly transcribed and answered 80% of the time.
- Users report feeling "safe" using the bot in feedback samples.

## Post-MVP Vision

### Phase 2 Features
- **Pensioner Services:** Deep integration for Life Certificate Renewal assistance (checklists, Umang links).
- **Local Language Support:** Hindi, Tamil, Bengali, etc.
- **Local Trust Endorsements:** "Recommended by Zilla Panchayat" badges.

### Long-term Vision
- **Proactive Eligibility Engine:** A system that alerts users when they qualify for a *new* scheme.
- **Community features:** Safe, moderated forums for seniors to share tips.

## Technical Considerations

### Platform Requirements
- **Target Platforms:** WhatsApp (via Meta Business API).
- **Performance:** Responses must generate within <3 seconds to prevent "is it working?" anxiety.

### Technology Preferences
- **Backend:** Python/Node.js (for AI logic).
- **AI/LLM:** Optimized for RAG (Retrieval Augmented Generation) on government scheme documents.
- **Speech Services:** Robust STT/TTS engine (e.g., Google, OpenAI, or Azure) with Indian accent support.

### Constraints & Assumptions
- **Budget:** Low-cost infrastructure (Bootstrap/MVP phase).
- **Resources:** 1-2 Developers, 1 Content/UX Writer.
- **Technical:** WhatsApp API costs per conversation must be monitored.
- **Assumption:** Users have a basic smartphone capable of running WhatsApp.

## Risks & Open Questions

### Key Risks
- **Data Hallucination:** AI giving incorrect eligibility advice. (Mitigation: Strict RAG guardrails).
- **User Trust:** Seniors refusing to engage due to scam fears. (Mitigation: Social proof, heavy branding).
- **WhatsApp API Costs:** Scaling costs could be high. (Mitigation: Efficient flow design).

### Open Questions
- How do we legally verify "Senior" status without asking for sensitive IDs in chat?
- What are the precise limitations of WhatsApp's "Quick Reply" buttons for complex menus?

## Next Steps
1.  **PM Handoff:** Product Owner to convert this Brief into detailed User Stories (e.g., "As Ramesh, I want to hear the answer in audio...").
2.  **Tech Spike:** Verify Speech-to-Text accuracy for Indian English accents.
3.  **Content Draft:** Write the "Bite-Sized" content for the new schemes (Pension, Insurance).
