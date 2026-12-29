---
title: Mobile First UX Design Requirements and Testing Approaches
description: Stable mobile guidelines, platform evidence, scoped QA procedures and
  agentic experience requirements.
document_type: mobile design and test-planning guidance
language: en-GB
status: draft
document_id: DFW-LBA-DOC-014
canonical_repository: Double-FW/The-Little-Book-of-Accessibility
canonical_path: Knowledge Base Documents/Mobile First Accessibility UX Design Requirements and Testing Approaches.md
canonical_url: https://github.com/Double-FW/The-Little-Book-of-Accessibility/blob/main/Knowledge%20Base%20Documents/Mobile%20First%20Accessibility%20UX%20Design%20Requirements%20and%20Testing%20Approaches.md
metadata_revision: '2026-12-29'
repository_license: MIT
rag_source_id: S014
guideline_namespace: DFW-LBA-MOB
review:
  approval_status: unknown
license: NOASSERTION
---

# Mobile First UX Design Requirements and Testing Approaches

---

This is draft mobile UX and test-planning guidance, not an independent conformance standard. The must/should labels express proposed design expectations in this guide; verify applicable requirements, platform behaviour, test conditions and exceptions separately. A checked item is scoped evidence, not confirmation of accessibility across all users or contexts. Use [Accessibility Testing, Evaluation and Assurance](Accessibility%20Testing%2C%20Evaluation%20and%20Assurance.md) for the distinction between test evidence, experience and formal conclusions. The platform comparison below is reviewed on 29 December 2026. Keep the Double FW design expectations distinct from vendor advice and standards. WCAG 2.2 is a web Recommendation; [WCAG2ICT](https://www.w3.org/WAI/standards-guidelines/wcag/non-web-ict/) is informative guidance for non-web ICT, and [W3C mobile accessibility](https://www.w3.org/WAI/standards-guidelines/mobile/) identifies WCAG2Mobile as work in progress. Apply the relevant contractual or regulatory standard separately.

**How to use the evidence:** each guideline links to supporting design/technical guidance and relevant Double FW QA requirements and assessment procedures. A canonical entry defines an expected result, not an executable test. A web procedure is partial evidence for a cross-platform guideline: it cannot establish native iOS or Android behaviour. Where a procedure fully checks a narrowly defined condition, report that condition only. Record pass, fail, inconclusive, not tested or justified not applicable separately; do not turn missing evidence into a pass. Consult the [QA assurance model](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/Accessibility_Assurance_Framework_and_Execution_Model.md) and [WCAG relationship register](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/Canonical_WCAG_AA_Relationship_Register.md) before making a standards claim.

## Find a guideline

Use the [mobile guideline index](../Mobile_Guideline_Index.md) to find a specific ID and copy its stable link. Guidelines are grouped by topic below. The title-based headings and their existing links are retained.

- [Foundational Principles](#foundational-principles)
- [Audio and Video](#audio-and-video)
- [Design Requirements](#design-requirements)
- [Editorial and Content](#editorial-and-content)
- [Focus and Navigation](#focus-and-navigation)
- [Structural Requirements](#structural-requirements)
- [Text Equivalents](#text-equivalents)
- [Additional platform and mobile interaction requirements](#additional-platform-and-mobile-interaction-requirements)
- [Agentic-supported and automated mobile experiences](#agentic-supported-and-automated-mobile-experiences)

**Referencing guidelines:** use the full identifier and stable ID link, rather than the guideline number alone. Identifiers are permanent within this namespace, independent of the order, title or section. New guidelines receive the next unused number; do not renumber or reuse retired IDs. See the index for maintenance rules. The IDs identify Double FW guidance, not WCAG success criteria, QA test IDs or evidence of conformance.

## Foundational Principles

Accessible mobile applications and websites must be designed and developed using approaches that ensure compatibility, predictability, and inclusivity across different user needs and technologies.

---

<a name="dfw-lba-mob-001"></a>

### Use platform and web standards as intended

**Guideline ID:** DFW-LBA-MOB-001

**Requirement**

Applications and websites must follow platform and web standards in their intended way. Deviating from standard implementation introduces risk, particularly for users who depend on platform-level accessibility features such as screen readers, magnification, or alternative input systems.

**Approach**

Use familiar platform patterns, with explicit accessible alternatives and semantic information where custom implementation is necessary.

**Testing Procedure**

Complete representative tasks with the supported platform accessibility features and input methods; inspect each custom control and changed state.

**Outcome**

People can complete the scoped tasks predictably with their chosen supported interaction method.

**Supporting guidance**

- [Apple Human Interface Guidelines: Accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility)
- [Android accessibility principles](https://developer.android.com/guide/topics/ui/accessibility/principles)
- [Double FW multimodal design methodology](https://github.com/Double-FW/Design_Thinking/blob/main/methodology/multimodal-design/meaning-input-output-and-continuity.md)

**Related QA evidence**

[Canonical Test Library](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/Canonical%20Test%20Library.md) entries 71, 91–94, 157 (requirements/outcomes, not executable checks). [AUTO-08](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/Accessibility_QA_Axe_Core_Keyboard_Test_Plan.md#auto-08-component-names-and-aria) (web procedure). [Keyboard-T01](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/Accessibility_QA_Axe_Core_Keyboard_Test_Plan.md#keyboard-t01-keyboard-operation) (web procedure). Partial: inspect controls and operate representative journeys; no comprehensive standards-use test.

---

<a name="dfw-lba-mob-002"></a>

### Use standard interface controls where possible

**Guideline ID:** DFW-LBA-MOB-002

**Requirement**

Standard interface controls inherently include accessibility semantics, behaviours, and compatibility with assistive technologies. Custom controls often fail to replicate these fully, which can result in reduced usability or complete inaccessibility.

**Approach**

Use familiar platform patterns, with explicit accessible alternatives and semantic information where custom implementation is necessary.

**Testing Procedure**

Complete representative tasks with the supported platform accessibility features and input methods; inspect each custom control and changed state.

**Outcome**

People can complete the scoped tasks predictably with their chosen supported interaction method.

**Supporting guidance**

- [Android accessibility principles](https://developer.android.com/guide/topics/ui/accessibility/principles)
- [Apple VoiceOver evaluation criteria](https://developer.apple.com/help/app-store-connect/manage-app-accessibility/voiceover-evaluation-criteria/)

**Related QA evidence**

[Canonical Test Library](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/Canonical%20Test%20Library.md) entries 93, 157, 181 (requirements/outcomes, not executable checks). [Keyboard-T01](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/Accessibility_QA_Axe_Core_Keyboard_Test_Plan.md#keyboard-t01-keyboard-operation) (web procedure). [AUTO-08](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/Accessibility_QA_Axe_Core_Keyboard_Test_Plan.md#auto-08-component-names-and-aria) (web procedure). Partial: standard keyboard/media operation and state; a native control is not automatically accessible.

---

<a name="dfw-lba-mob-003"></a>

### Support platform accessibility

**Guideline ID:** DFW-LBA-MOB-003

**Requirement**

All functionality and content must work alongside native accessibility features rather than overriding or disabling them. Users may rely on multiple accessibility features simultaneously, and systems must support this flexibility.

**Approach**

Use familiar platform patterns, with explicit accessible alternatives and semantic information where custom implementation is necessary.

**Testing Procedure**

Complete representative tasks with the supported platform accessibility features and input methods; inspect each custom control and changed state.

**Outcome**

People can complete the scoped tasks predictably with their chosen supported interaction method.

**Supporting guidance**

- [Apple system accessibility testing](https://developer.apple.com/documentation/accessibility/testing-system-accessibility-features-in-your-app)
- [Android accessibility testing](https://developer.android.com/guide/topics/ui/accessibility/testing)
- [Double FW multimodal design methodology](https://github.com/Double-FW/Design_Thinking/blob/main/methodology/multimodal-design/meaning-input-output-and-continuity.md)

**Related QA evidence**

[Canonical Test Library](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/Canonical%20Test%20Library.md) entries 107, 21, 30 (requirements/outcomes, not executable checks). Partial: test compatibility and combinations of actual platform features; no universal compatibility test.

---

<a name="dfw-lba-mob-004"></a>

### Support multiple modes of interaction

**Guideline ID:** DFW-LBA-MOB-004

**Requirement**

Users must be able to interact with content using different input methods, including touch, keyboard, voice, and assistive technologies. No single method should be required to complete an action.

**Approach**

Use familiar platform patterns, with explicit accessible alternatives and semantic information where custom implementation is necessary.

**Testing Procedure**

Complete representative tasks with the supported platform accessibility features and input methods; inspect each custom control and changed state.

**Outcome**

People can complete the scoped tasks predictably with their chosen supported interaction method.

**Supporting guidance**

- [Apple Human Interface Guidelines: Accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility)
- [Android accessibility principles](https://developer.android.com/guide/topics/ui/accessibility/principles)
- [Double FW multimodal design methodology](https://github.com/Double-FW/Design_Thinking/blob/main/methodology/multimodal-design/meaning-input-output-and-continuity.md)

**Related QA evidence**

[Canonical Test Library](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/Canonical%20Test%20Library.md) entries 91–93, 107–109 (requirements/outcomes, not executable checks). [Keyboard-T01](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/Accessibility_QA_Axe_Core_Keyboard_Test_Plan.md#keyboard-t01-keyboard-operation) (web procedure). Partial: keyboard operation fully checks the scoped keyboard task; native voice/switch/touch remain separate.

---

## Audio and Video

<a name="dfw-lba-mob-005"></a>

### Alternatives for audio and visual content (must)

**Guideline ID:** DFW-LBA-MOB-005

**Requirement**

Provide appropriate equivalents for meaningful audio and visual information, taking into account live versus recorded media, whether sound or vision conveys information, and the applicable standard. Captions convey relevant speech and non-speech sounds; a transcript does not automatically substitute for synchronised captions or audio description. These alternatives ensure that users who cannot perceive one modality can still access the same information.

**Approach**

Provide equivalent information across multiple modalities. Ensure synchronisation between media and its alternatives.

**Testing Procedure**

- Identify media containing meaningful audio or visual information
- Verify that speech and meaningful sounds in video have accurate synchronised captions; assess audio-only content and alternatives in context
- Verify that visual content is described via audio or text

**Outcome**

- Appropriate captions or other media alternatives are accurate and synchronised when applicable
- Visual information is described or otherwise accessible

**Supporting guidance**

- [Apple Human Interface Guidelines: Accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility)
- [Android accessibility principles](https://developer.android.com/guide/topics/ui/accessibility/principles)
- [WCAG 2.2 1.2](https://www.w3.org/TR/WCAG22/#time-based-media)

**Related QA evidence**

[Canonical Test Library](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/Canonical%20Test%20Library.md) entries 183, 184 (requirements/outcomes, not executable checks). [AUTO-15](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/Accessibility_QA_Axe_Core_Keyboard_Test_Plan.md#auto-15-audio-and-video-markers) (web procedure). Partial: media markers do not establish equivalent meaning, accuracy or timing.

---

<a name="dfw-lba-mob-006"></a>

### Autoplay (must not)

**Guideline ID:** DFW-LBA-MOB-006

**Requirement**

Audio must not play automatically unless users are clearly informed and provided with immediate controls to stop, pause, or mute playback.

**Approach**

Prefer user-initiated playback, consistent with [controllable media guidance](Multimodal_Digital_Product_and_Service_Design_Guidance.md#13-provide-controllable-and-equivalent-media). If automatic playback is proposed, verify the applicable restrictions and ensure the user can control it immediately without needing to perceive the sound.

**Testing Procedure**

- Identify screens where media loads
- Verify whether audio plays automatically
- Check for warning and control availability

**Outcome**

- Audio does not autoplay, or
- Users are warned and can control playback immediately

**Supporting guidance**

- [WCAG 2.2 1.4.2](https://www.w3.org/TR/WCAG22/#audio-control)
- [WCAG 2.2 2.2.2](https://www.w3.org/TR/WCAG22/#pause-stop-hide)
- [Double FW multimodal design methodology](https://github.com/Double-FW/Design_Thinking/blob/main/methodology/multimodal-design/meaning-input-output-and-continuity.md)

**Related QA evidence**

[Canonical Test Library](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/Canonical%20Test%20Library.md) entries 28, 29, 182 (requirements/outcomes, not executable checks). [AUTO-15](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/Accessibility_QA_Axe_Core_Keyboard_Test_Plan.md#auto-15-audio-and-video-markers) (web procedure). [AUTO-16](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/Accessibility_QA_Axe_Core_Keyboard_Test_Plan.md#auto-16-moving-and-timed-content) (web procedure). Partial: confirm actual start, duration and control. WCAG 1.4.2 addresses automatically playing audio lasting over three seconds; Double FW prefers user initiation and immediate controls, not merely meeting that threshold.

---

<a name="dfw-lba-mob-007"></a>

### Metadata (should)

**Guideline ID:** DFW-LBA-MOB-007

**Requirement**

Media should include descriptive metadata such as duration, format, and availability of alternative versions.

**Approach**

Provide clear descriptive information to support user decision-making and navigation.

**Testing Procedure**

- Inspect media metadata
- Verify presence of descriptive information

**Outcome**

- Metadata is present and accurate

**Supporting guidance**

- [Apple VoiceOver evaluation criteria](https://developer.apple.com/help/app-store-connect/manage-app-accessibility/voiceover-evaluation-criteria/)
- [Double FW multimodal design methodology](https://github.com/Double-FW/Design_Thinking/blob/main/methodology/multimodal-design/meaning-input-output-and-continuity.md)

**Related QA evidence**

[Canonical Test Library](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/Canonical%20Test%20Library.md) entries 88, 187 (requirements/outcomes, not executable checks). Partial: verify descriptive information and its equivalent presentation; no complete media metadata test.

---

<a name="dfw-lba-mob-008"></a>

### Volume control (should)

**Guideline ID:** DFW-LBA-MOB-008

**Requirement**

Users should be able to independently control different audio layers.

**Approach**

Separate audio channels where possible to allow selective adjustment.

**Testing Procedure**

- Identify media with multiple audio layers
- Verify independent control

**Outcome**

- Users can adjust or mute different audio components

**Supporting guidance**

- [WCAG 2.2 1.4.2](https://www.w3.org/TR/WCAG22/#audio-control)
- [Double FW multimodal design methodology](https://github.com/Double-FW/Design_Thinking/blob/main/methodology/multimodal-design/meaning-input-output-and-continuity.md)

**Related QA evidence**

[Canonical Test Library](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/Canonical%20Test%20Library.md) entries 31, 28 (requirements/outcomes, not executable checks). Partial: verify separately controllable streams where feasible; WCAG audio control does not mandate mixing every individual track.

---

<a name="dfw-lba-mob-009"></a>

### Audio conflict (should not)

**Guideline ID:** DFW-LBA-MOB-009

**Requirement**

Media audio must not interfere with assistive technology output.

**Approach**

Ensure that audio from media does not overlap or obscure assistive technology speech.

**Testing Procedure**

- Enable assistive technology
- Play media
- Verify clarity of assistive output

**Outcome**

- Assistive technology remains clearly audible

**Supporting guidance**

- [Apple Human Interface Guidelines: Accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility)
- [Apple system accessibility testing](https://developer.apple.com/documentation/accessibility/testing-system-accessibility-features-in-your-app)
- [Double FW multimodal design methodology](https://github.com/Double-FW/Design_Thinking/blob/main/methodology/multimodal-design/meaning-input-output-and-continuity.md)

**Related QA evidence**

[Canonical Test Library](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/Canonical%20Test%20Library.md) entries 30 (requirements/outcomes, not executable checks). Matching expected outcome; no verified automated native procedure. Test speech intelligibility using actual AT and media combinations.

---

## Design Requirements

<a name="dfw-lba-mob-010"></a>

### Colour contrast (must)

**Guideline ID:** DFW-LBA-MOB-010

**Requirement**

Text and visual elements must have sufficient contrast with their background.

**Approach**

Ensure visual clarity in default, light, dark and increased-contrast appearances, including interaction states. For web WCAG AA assessment use 4.5:1 for ordinary text and 3:1 for qualifying large text and relevant non-text UI/graphics, subject to the criteria’s scope and exceptions. Apple’s native contrast advice is not a substitute for the applicable standard.

**Testing Procedure**

- Identify text and visual elements
- Measure contrast between foreground and background

**Outcome**

- Measured values meet the applicable thresholds in tested states; readability still requires experience evaluation

**Supporting guidance**

- [Apple Human Interface Guidelines: Accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility)
- [Android accessible Views](https://developer.android.com/guide/topics/ui/accessibility/views/apps-views)
- [WCAG 2.2 1.4.3](https://www.w3.org/TR/WCAG22/#contrast-minimum)
- [WCAG 2.2 1.4.11](https://www.w3.org/TR/WCAG22/#non-text-contrast)

**Related QA evidence**

[Canonical Test Library](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/Canonical%20Test%20Library.md) entries 8–12 (requirements/outcomes, not executable checks). [AUTO-12](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/Accessibility_QA_Axe_Core_Keyboard_Test_Plan.md#auto-12-colour-contrast-and-link-distinction) (web procedure). [Focus-T08](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/Accessibility_QA_Axe_Core_Keyboard_Test_Plan.md#focus-t08-focus-indicator-contrast) (web procedure). Partial: automated contrast can check eligible sampled text; manually assess states, icons, gradients and non-text boundaries.

---

<a name="dfw-lba-mob-011"></a>

### Colour and meaning (must not)

**Guideline ID:** DFW-LBA-MOB-011

**Requirement**

Colour must not be the only method of conveying meaning.

**Approach**

Provide additional indicators such as text, icons, or patterns.

**Testing Procedure**

- Identify uses of colour to convey meaning
- Verify alternative indicators exist

**Outcome**

- Meaning is conveyed without reliance on colour alone

**Supporting guidance**

- [Apple Human Interface Guidelines: Accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility)
- [Android accessibility principles](https://developer.android.com/guide/topics/ui/accessibility/principles)
- [WCAG 2.2 1.4.1](https://www.w3.org/TR/WCAG22/#use-of-color)

**Related QA evidence**

[Canonical Test Library](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/Canonical%20Test%20Library.md) entries 1–7 (requirements/outcomes, not executable checks). [AUTO-12](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/Accessibility_QA_Axe_Core_Keyboard_Test_Plan.md#auto-12-colour-contrast-and-link-distinction) (web procedure). Partial: inspect meaning in all states; automation covers only selected contrast/link checks.

---

<a name="dfw-lba-mob-012"></a>

### Styling and readability (must)

**Guideline ID:** DFW-LBA-MOB-012

**Requirement**

Content must remain usable when styling is removed or unsupported.

**Approach**

Separate structure from presentation and ensure content remains functional.

**Testing Procedure**

- For web, remove or disable styling; for native apps, inspect at supported system appearance and accessibility settings
- Verify content usability

**Outcome**

- Content remains readable and functional

**Supporting guidance**

- [Apple Human Interface Guidelines: Accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility)
- [WCAG 2.2 1.3.1](https://www.w3.org/TR/WCAG22/#info-and-relationships)
- [WCAG 2.2 1.4.12](https://www.w3.org/TR/WCAG22/#text-spacing)

**Related QA evidence**

[Canonical Test Library](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/Canonical%20Test%20Library.md) entries 14–21, 58, 62 (requirements/outcomes, not executable checks). [AUTO-13](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/Accessibility_QA_Axe_Core_Keyboard_Test_Plan.md#auto-13-text-spacing-and-zoom-restrictions) (web procedure). [AUTO-01](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/Accessibility_QA_Axe_Core_Keyboard_Test_Plan.md#auto-01-structure-and-relationships) (web procedure). Partial: web style removal is diagnostic, not a general native technique or conformance requirement.

---

<a name="dfw-lba-mob-013"></a>

### Touch target size (must)

**Guideline ID:** DFW-LBA-MOB-013

**Requirement**

Interactive elements must be large enough for accurate interaction.

**Approach**

Design hit areas, not just visible icons, for limited precision. Double FW recommends targeting the platform defaults: iOS/iPadOS 44 × 44 pt (Apple lists a 28 × 28 pt minimum); Android recommends at least 48 × 48 dp. Web WCAG 2.2 AA criterion 2.5.8 uses 24 × 24 CSS px or its defined alternative conditions/exceptions. These units and thresholds are not interchangeable. Do not use the smaller minima as the default design target.

**Testing Procedure**

- Identify all interactive elements
- Verify size meets minimum requirements

**Outcome**

- All targets are large enough to interact with comfortably

**Supporting guidance**

- [Apple Human Interface Guidelines: Accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility)
- [Android accessible Views](https://developer.android.com/guide/topics/ui/accessibility/views/apps-views)
- [A11y Collective: mobile app accessibility](https://www.a11y-collective.com/blog/mobile-app-accessibility/)
- [WCAG 2.2 2.5.8](https://www.w3.org/TR/WCAG22/#target-size-minimum)

**Related QA evidence**

[Canonical Test Library](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/Canonical%20Test%20Library.md) entries 109, 110 (requirements/outcomes, not executable checks). [AUTO-14](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/Accessibility_QA_Axe_Core_Keyboard_Test_Plan.md#auto-14-pointer-target-size) (web procedure). Partial: AUTO-14 assesses supported web targets, not native point/dp dimensions or ease of activation.

---

<a name="dfw-lba-mob-014"></a>

### Spacing (should)

**Guideline ID:** DFW-LBA-MOB-014

**Requirement**

Interactive elements should have sufficient inactive space around them.

**Approach**

Reduce accidental activation by separating controls.

**Testing Procedure**

- Inspect spacing between controls

**Outcome**

- Controls do not overlap or touch

**Supporting guidance**

- [Apple Human Interface Guidelines: Accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility)
- [Android accessible Views](https://developer.android.com/guide/topics/ui/accessibility/views/apps-views)
- [WCAG 2.2 2.5.8](https://www.w3.org/TR/WCAG22/#target-size-minimum)

**Related QA evidence**

[Canonical Test Library](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/Canonical%20Test%20Library.md) entries 109, 110 (requirements/outcomes, not executable checks). [AUTO-14](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/Accessibility_QA_Axe_Core_Keyboard_Test_Plan.md#auto-14-pointer-target-size) (web procedure). Partial: assess actual hit areas and neighbours; not all spacing comfort is covered.

---

<a name="dfw-lba-mob-015"></a>

### Content resizing (must)

**Guideline ID:** DFW-LBA-MOB-015

**Requirement**

Users must be able to adjust text size and interface scaling.

**Approach**

Support Dynamic Type on iOS/iPadOS, Android font and display scaling, and browser zoom on web. Reflow without clipping or losing controls; check the largest supported settings, long content and landscape. Web 200% text resizing and reflow are separate applicable checks, not device scaling specifications.

**Testing Procedure**

- Increase text size
- Zoom interface
- Verify usability

**Outcome**

- Content remains accessible and usable

**Supporting guidance**

- [Apple Human Interface Guidelines: Accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility)
- [Apple system accessibility testing](https://developer.apple.com/documentation/accessibility/testing-system-accessibility-features-in-your-app)
- [WCAG 2.2 1.4.4](https://www.w3.org/TR/WCAG22/#resize-text)
- [WCAG 2.2 1.4.10](https://www.w3.org/TR/WCAG22/#reflow)

**Related QA evidence**

[Canonical Test Library](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/Canonical%20Test%20Library.md) entries 14–21 (requirements/outcomes, not executable checks). [AUTO-13](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/Accessibility_QA_Axe_Core_Keyboard_Test_Plan.md#auto-13-text-spacing-and-zoom-restrictions) (web procedure). Partial: web zoom restrictions are not proof of layout reflow or Dynamic Type/Android font scale.

---

<a name="dfw-lba-mob-016"></a>

### Actionable elements (must)

**Guideline ID:** DFW-LBA-MOB-016

**Requirement**

Interactive elements must be clearly distinguishable.

**Approach**

Use visual and semantic cues to indicate interactivity.

**Testing Procedure**

- Identify actionable elements
- Verify visual and assistive clarity

**Outcome**

- Users can distinguish actionable elements

**Supporting guidance**

- [Apple Human Interface Guidelines: Accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility)
- [Android accessibility principles](https://developer.android.com/guide/topics/ui/accessibility/principles)
- [Apple VoiceOver evaluation criteria](https://developer.apple.com/help/app-store-connect/manage-app-accessibility/voiceover-evaluation-criteria/)

**Related QA evidence**

[Canonical Test Library](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/Canonical%20Test%20Library.md) entries 6, 71, 81, 82, 93 (requirements/outcomes, not executable checks). [AUTO-08](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/Accessibility_QA_Axe_Core_Keyboard_Test_Plan.md#auto-08-component-names-and-aria) (web procedure). [Keyboard-T01](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/Accessibility_QA_Axe_Core_Keyboard_Test_Plan.md#keyboard-t01-keyboard-operation) (web procedure). Partial: name and keyboard checks do not establish visual affordance or native actions.

---

<a name="dfw-lba-mob-017"></a>

### Visible focus (must)

**Guideline ID:** DFW-LBA-MOB-017

**Requirement**

Focused elements must have a clear visual indication where the interaction mode uses visible focus; preserve platform screen-reader and switch-control highlights.

**Approach**

Provide consistent focus styling across interaction modes.

**Testing Procedure**

- Navigate through elements
- Observe focus indicators

**Outcome**

- Focus is visible and distinguishable in the tested interaction modes and states

**Supporting guidance**

- [Apple system accessibility testing](https://developer.apple.com/documentation/accessibility/testing-system-accessibility-features-in-your-app)
- [Android accessibility testing](https://developer.android.com/guide/topics/ui/accessibility/testing)
- [WCAG 2.2 2.4.7](https://www.w3.org/TR/WCAG22/#focus-visible)
- [WCAG 2.2 2.4.11](https://www.w3.org/TR/WCAG22/#focus-not-obscured-minimum)

**Related QA evidence**

[Canonical Test Library](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/Canonical%20Test%20Library.md) entries 5, 10, 95, 96 (requirements/outcomes, not executable checks). [Focus-T02](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/Accessibility_QA_Axe_Core_Keyboard_Test_Plan.md#focus-t02-visible-focus) (web procedure). [Focus-T03](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/Accessibility_QA_Axe_Core_Keyboard_Test_Plan.md#focus-t03-focus-not-entirely-obscured) (web procedure). [Focus-T08](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/Accessibility_QA_Axe_Core_Keyboard_Test_Plan.md#focus-t08-focus-indicator-contrast) (web procedure). Full for the scoped visible keyboard focus observation using Focus-T02; partial for all other input modes and screen states.

---

<a name="dfw-lba-mob-018"></a>

### Consistency (should)

**Guideline ID:** DFW-LBA-MOB-018

**Requirement**

Interfaces should behave consistently.

**Approach**

Maintain consistent layout, behaviour, and terminology.

**Testing Procedure**

- Compare repeated patterns across screens

**Outcome**

- Patterns behave predictably

**Supporting guidance**

- [Apple Human Interface Guidelines: Accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility)
- [WCAG 2.2 3.2.3](https://www.w3.org/TR/WCAG22/#consistent-navigation)
- [WCAG 2.2 3.2.4](https://www.w3.org/TR/WCAG22/#consistent-identification)

**Related QA evidence**

[Canonical Test Library](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/Canonical%20Test%20Library.md) entries 93, 98, 200 (requirements/outcomes, not executable checks). Partial: compare equivalent controls and journeys; no full consistency procedure.

---

<a name="dfw-lba-mob-019"></a>

### Choice (must)

**Guideline ID:** DFW-LBA-MOB-019

**Requirement**

Multiple interaction methods must be available.

**Approach**

Support touch, keyboard, voice, and assistive inputs.

**Testing Procedure**

- Attempt interaction using different input methods

**Outcome**

- Multiple interaction methods are supported

**Supporting guidance**

- [Apple Human Interface Guidelines: Accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility)
- [Android accessibility principles](https://developer.android.com/guide/topics/ui/accessibility/principles)
- [A11y Collective: mobile app accessibility](https://www.a11y-collective.com/blog/mobile-app-accessibility/)
- [Double FW multimodal design methodology](https://github.com/Double-FW/Design_Thinking/blob/main/methodology/multimodal-design/meaning-input-output-and-continuity.md)

**Related QA evidence**

[Canonical Test Library](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/Canonical%20Test%20Library.md) entries 91–93, 107–109 (requirements/outcomes, not executable checks). [Keyboard-T01](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/Accessibility_QA_Axe_Core_Keyboard_Test_Plan.md#keyboard-t01-keyboard-operation) (web procedure). Partial: keyboard check confirms tested keyboard operation only; test voice, switch and alternative gestures independently.

---

<a name="dfw-lba-mob-020"></a>

### Adjustability (should)

**Guideline ID:** DFW-LBA-MOB-020

**Requirement**

Users should be able to adjust experience based on ability and preference.

**Approach**

Provide settings for difficulty, speed, visual and audio preferences.

**Testing Procedure**

- Identify adjustable settings
- Verify functionality

**Outcome**

- Users can customise their experience

**Supporting guidance**

- [Apple Human Interface Guidelines: Accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility)
- [Apple system accessibility testing](https://developer.apple.com/documentation/accessibility/testing-system-accessibility-features-in-your-app)
- [Double FW multimodal design methodology](https://github.com/Double-FW/Design_Thinking/blob/main/methodology/multimodal-design/meaning-input-output-and-continuity.md)

**Related QA evidence**

[Canonical Test Library](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/Canonical%20Test%20Library.md) entries 15, 21, 22, 31, 197 (requirements/outcomes, not executable checks). Partial: test system and in-app preference behaviour, persistence and combinations.

---

<a name="dfw-lba-mob-021"></a>

### Flicker (must not)

**Guideline ID:** DFW-LBA-MOB-021

**Requirement**

As a Double FW design expectation avoid flashing content. WCAG 2.2 SC 2.3.1 permits content within its defined flash thresholds or no more than three flashes in a one-second period; assess the actual content rather than treating a simple count as complete evidence.

**Approach**

Avoid visual patterns that may trigger adverse reactions.

**Testing Procedure**

- Identify flashing content
- Measure frequency

**Outcome**

- Assess against the applicable flashing requirements using an appropriate method; a warning or playback control is not evidence that flashing content satisfies those requirements. Do not claim safety from a frequency check alone.

**Supporting guidance**

- [Apple Human Interface Guidelines: Accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility)
- [WCAG 2.2 2.3.1](https://www.w3.org/TR/WCAG22/#three-flashes-or-below-threshold)

**Related QA evidence**

[Canonical Test Library](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/Canonical%20Test%20Library.md) entries 26, 27 (requirements/outcomes, not executable checks). Partial: use suitable flash analysis; frequency and warnings alone do not prove safety.

---

## Editorial and Content

<a name="dfw-lba-mob-022"></a>

### Consistent labelling (should)

**Guideline ID:** DFW-LBA-MOB-022

**Requirement**

Labels should be consistent across the system.

**Approach**

Use shared terminology and naming conventions.

**Testing Procedure**

- Compare repeated elements

**Outcome**

- Labels are consistent

**Supporting guidance**

- [Android accessibility principles](https://developer.android.com/guide/topics/ui/accessibility/principles)
- [Apple VoiceOver evaluation criteria](https://developer.apple.com/help/app-store-connect/manage-app-accessibility/voiceover-evaluation-criteria/)
- [WCAG 2.2 3.2.4](https://www.w3.org/TR/WCAG22/#consistent-identification)

**Related QA evidence**

[Canonical Test Library](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/Canonical%20Test%20Library.md) entries 71–76, 81, 82 (requirements/outcomes, not executable checks). [AUTO-08](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/Accessibility_QA_Axe_Core_Keyboard_Test_Plan.md#auto-08-component-names-and-aria) (web procedure). Partial: naming checks do not compare terminology across screens.

---

<a name="dfw-lba-mob-023"></a>

### Indicating language (must)

**Guideline ID:** DFW-LBA-MOB-023

**Requirement**

The language must be specified and changes indicated.

**Approach**

Ensure correct pronunciation and comprehension.

**Testing Procedure**

- Verify language settings
- Check multilingual content

**Outcome**

- Language is correctly identified and applied

**Supporting guidance**

- [Apple VoiceOver evaluation criteria](https://developer.apple.com/help/app-store-connect/manage-app-accessibility/voiceover-evaluation-criteria/)
- [WCAG 2.2 3.1.1](https://www.w3.org/TR/WCAG22/#language-of-page)
- [WCAG 2.2 3.1.2](https://www.w3.org/TR/WCAG22/#language-of-parts)

**Related QA evidence**

[Canonical Test Library](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/Canonical%20Test%20Library.md) entries 41–43 (requirements/outcomes, not executable checks). [AUTO-07](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/Accessibility_QA_Axe_Core_Keyboard_Test_Plan.md#auto-07-language-metadata) (web procedure). Partial: rule-valid metadata is not necessarily correct language; test speech with multilingual content.

---

<a name="dfw-lba-mob-024"></a>

### Instructions (should)

**Guideline ID:** DFW-LBA-MOB-024

**Requirement**

Clear instructions should support user interaction.

**Approach**

Provide concise, accessible guidance when needed.

**Testing Procedure**

- Identify interactive elements
- Verify presence of instructions

**Outcome**

- Users understand how to interact

**Supporting guidance**

- [Android accessibility principles](https://developer.android.com/guide/topics/ui/accessibility/principles)
- [Apple VoiceOver evaluation criteria](https://developer.apple.com/help/app-store-connect/manage-app-accessibility/voiceover-evaluation-criteria/)
- [WCAG 2.2 3.3.2](https://www.w3.org/TR/WCAG22/#labels-or-instructions)
- [WCAG 2.2 1.3.3](https://www.w3.org/TR/WCAG22/#sensory-characteristics)

**Related QA evidence**

[Canonical Test Library](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/Canonical%20Test%20Library.md) entries 72, 78, 116 (requirements/outcomes, not executable checks). [AUTO-10](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/Accessibility_QA_Axe_Core_Keyboard_Test_Plan.md#auto-10-forms-and-input-purpose) (web procedure). Partial: inspect relevance and comprehension; name presence alone is insufficient.

---

## Focus and Navigation

<a name="dfw-lba-mob-025"></a>

### Focusable elements (must)

**Guideline ID:** DFW-LBA-MOB-025

**Requirement**

All available interactive elements must be reachable and operable through relevant supported assistive input approaches. Inactive and hidden controls must not create misleading focus stops.

**Approach**

Ensure accessibility across all input methods.

**Testing Procedure**

- Navigate using assistive technologies

**Outcome**

- All interactive elements can be focused

**Supporting guidance**

- [Apple VoiceOver evaluation criteria](https://developer.apple.com/help/app-store-connect/manage-app-accessibility/voiceover-evaluation-criteria/)
- [Android accessibility testing](https://developer.android.com/guide/topics/ui/accessibility/testing)
- [WCAG 2.2 2.1.1](https://www.w3.org/TR/WCAG22/#keyboard)

**Related QA evidence**

[Canonical Test Library](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/Canonical%20Test%20Library.md) entries 91–93, 103 (requirements/outcomes, not executable checks). [Keyboard-T01](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/Accessibility_QA_Axe_Core_Keyboard_Test_Plan.md#keyboard-t01-keyboard-operation) (web procedure). [Focus-T07](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/Accessibility_QA_Axe_Core_Keyboard_Test_Plan.md#focus-t07-visually-hidden-controls-revealed-on-focus) (web procedure). Full for scoped keyboard reachability and operation when explicitly tested; partial for all native focus modes.

---

<a name="dfw-lba-mob-026"></a>

### Keyboard trap (must not)

**Guideline ID:** DFW-LBA-MOB-026

**Requirement**

Users must be able to exit components and continue the task. A modal may intentionally contain focus while open, provided it has an accessible exit and restores focus appropriately.

**Approach**

Ensure no component traps focus.

**Testing Procedure**

- Navigate into and out of components

**Outcome**

- Focus is never trapped

**Supporting guidance**

- [Apple system accessibility testing](https://developer.apple.com/documentation/accessibility/testing-system-accessibility-features-in-your-app)
- [Android accessibility testing](https://developer.android.com/guide/topics/ui/accessibility/testing)
- [WCAG 2.2 2.1.2](https://www.w3.org/TR/WCAG22/#no-keyboard-trap)

**Related QA evidence**

[Canonical Test Library](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/Canonical%20Test%20Library.md) entries 94, 174 (requirements/outcomes, not executable checks). [Keyboard-T03](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/Accessibility_QA_Axe_Core_Keyboard_Test_Plan.md#keyboard-t03-leaving-components) (web procedure). [Keyboard-T04](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/Accessibility_QA_Axe_Core_Keyboard_Test_Plan.md#keyboard-t04-non-standard-exit-instructions) (web procedure). [Focus-T10](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/Accessibility_QA_Axe_Core_Keyboard_Test_Plan.md#focus-t10-modal-focus-entry-and-containment) (web procedure). Full for tested keyboard entry and exit conditions; partial across platform and AT configurations.

---

<a name="dfw-lba-mob-027"></a>

### Content order (must)

**Guideline ID:** DFW-LBA-MOB-027

**Requirement**

Content must follow a logical sequence.

**Approach**

Align reading order with logical structure.

**Testing Procedure**

- Navigate sequentially

**Outcome**

- Content is presented logically

**Supporting guidance**

- [Apple VoiceOver evaluation criteria](https://developer.apple.com/help/app-store-connect/manage-app-accessibility/voiceover-evaluation-criteria/)
- [Android accessibility principles](https://developer.android.com/guide/topics/ui/accessibility/principles)
- [WCAG 2.2 1.3.2](https://www.w3.org/TR/WCAG22/#meaningful-sequence)

**Related QA evidence**

[Canonical Test Library](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/Canonical%20Test%20Library.md) entries 60–62 (requirements/outcomes, not executable checks). [Focus-T01](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/Accessibility_QA_Axe_Core_Keyboard_Test_Plan.md#focus-t01-logical-focus-order) (web procedure). Partial: inspect reading order and native screen reader sequence; keyboard order is not identical.

---

<a name="dfw-lba-mob-028"></a>

### Focus order (must)

**Guideline ID:** DFW-LBA-MOB-028

**Requirement**

Interactive elements must follow a meaningful sequence.

**Approach**

Ensure navigation order matches user expectations.

**Testing Procedure**

- Tab or swipe through elements

**Outcome**

- Navigation order is logical

**Supporting guidance**

- [Apple VoiceOver evaluation criteria](https://developer.apple.com/help/app-store-connect/manage-app-accessibility/voiceover-evaluation-criteria/)
- [Android accessibility testing](https://developer.android.com/guide/topics/ui/accessibility/testing)
- [WCAG 2.2 2.4.3](https://www.w3.org/TR/WCAG22/#focus-order)

**Related QA evidence**

[Canonical Test Library](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/Canonical%20Test%20Library.md) entries 61, 97–102 (requirements/outcomes, not executable checks). [Focus-T01](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/Accessibility_QA_Axe_Core_Keyboard_Test_Plan.md#focus-t01-logical-focus-order) (web procedure). [Focus-T11](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/Accessibility_QA_Axe_Core_Keyboard_Test_Plan.md#focus-t11-focus-continuity-after-dynamic-changes) (web procedure). Full for tested web keyboard navigation sequence; partial for screen reader/switch traversal.

---

## Structural Requirements

<a name="dfw-lba-mob-029"></a>

### Headings and structure (must)

**Guideline ID:** DFW-LBA-MOB-029

**Requirement**

Content must follow a clear hierarchical structure.

**Approach**

Use headings and grouping to organise content.

**Testing Procedure**

- Inspect structure

**Outcome**

- Structure supports comprehension

**Supporting guidance**

- [Apple VoiceOver evaluation criteria](https://developer.apple.com/help/app-store-connect/manage-app-accessibility/voiceover-evaluation-criteria/)
- [Android accessibility principles](https://developer.android.com/guide/topics/ui/accessibility/principles)
- [WCAG 2.2 1.3.1](https://www.w3.org/TR/WCAG22/#info-and-relationships)
- [WCAG 2.2 2.4.6](https://www.w3.org/TR/WCAG22/#headings-and-labels)

**Related QA evidence**

[Canonical Test Library](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/Canonical%20Test%20Library.md) entries 54–59 (requirements/outcomes, not executable checks). [AUTO-03](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/Accessibility_QA_Axe_Core_Keyboard_Test_Plan.md#auto-03-headings) (web procedure). Partial: automated heading syntax does not prove meaningful hierarchy or native rotor navigation.

---

<a name="dfw-lba-mob-030"></a>

### Grouped elements (must)

**Guideline ID:** DFW-LBA-MOB-030

**Requirement**

Related elements must be programmatically grouped.

**Approach**

Ensure logical relationships are preserved.

**Testing Procedure**

- Inspect grouped components

**Outcome**

- Elements are grouped correctly

**Supporting guidance**

- [Android accessibility principles](https://developer.android.com/guide/topics/ui/accessibility/principles)
- [Apple VoiceOver evaluation criteria](https://developer.apple.com/help/app-store-connect/manage-app-accessibility/voiceover-evaluation-criteria/)
- [WCAG 2.2 1.3.1](https://www.w3.org/TR/WCAG22/#info-and-relationships)

**Related QA evidence**

[Canonical Test Library](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/Canonical%20Test%20Library.md) entries 63, 80, 119–121 (requirements/outcomes, not executable checks). [AUTO-01](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/Accessibility_QA_Axe_Core_Keyboard_Test_Plan.md#auto-01-structure-and-relationships) (web procedure). [AUTO-10](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/Accessibility_QA_Axe_Core_Keyboard_Test_Plan.md#auto-10-forms-and-input-purpose) (web procedure). Partial: inspect relationships, navigation and announcements.

---

## Text Equivalents

<a name="dfw-lba-mob-031"></a>

### Alternatives for non-text content (must)

**Guideline ID:** DFW-LBA-MOB-031

**Requirement**

Non-text content must have equivalent descriptions.

**Approach**

Provide meaningful alternatives reflecting purpose.

**Testing Procedure**

- Identify non-text elements
- Verify alternatives

**Outcome**

- Alternatives convey intent

**Supporting guidance**

- [Apple Human Interface Guidelines: Accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility)
- [Android accessibility principles](https://developer.android.com/guide/topics/ui/accessibility/principles)
- [WCAG 2.2 1.1.1](https://www.w3.org/TR/WCAG22/#non-text-content)

**Related QA evidence**

[Canonical Test Library](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/Canonical%20Test%20Library.md) entries 34–40, 82 (requirements/outcomes, not executable checks). [AUTO-11](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/Accessibility_QA_Axe_Core_Keyboard_Test_Plan.md#auto-11-images-and-graphical-objects) (web procedure). Partial: name presence is not equivalence; inspect meaningful visuals in context.

---

<a name="dfw-lba-mob-032"></a>

### Decorative content (must)

**Guideline ID:** DFW-LBA-MOB-032

**Requirement**

Decorative elements must be ignored by assistive technologies.

**Approach**

Remove non-essential content from accessibility layers.

**Testing Procedure**

- Inspect decorative elements

**Outcome**

- Decorative elements are hidden

**Supporting guidance**

- [Android accessibility principles](https://developer.android.com/guide/topics/ui/accessibility/principles)
- [Apple VoiceOver evaluation criteria](https://developer.apple.com/help/app-store-connect/manage-app-accessibility/voiceover-evaluation-criteria/)
- [WCAG 2.2 1.1.1](https://www.w3.org/TR/WCAG22/#non-text-content)

**Related QA evidence**

[Canonical Test Library](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/Canonical%20Test%20Library.md) entries 33, 64 (requirements/outcomes, not executable checks). [AUTO-11](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/Accessibility_QA_Axe_Core_Keyboard_Test_Plan.md#auto-11-images-and-graphical-objects) (web procedure). [AUTO-08](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/Accessibility_QA_Axe_Core_Keyboard_Test_Plan.md#auto-08-component-names-and-aria) (web procedure). Partial: verify decoration is silent without hiding meaningful controls.

---

<a name="dfw-lba-mob-033"></a>

### Roles, traits and properties (must)

**Guideline ID:** DFW-LBA-MOB-033

**Requirement**

Elements must expose correct semantic information.

**Approach**

Ensure all elements communicate purpose and state.

**Testing Procedure**

- Inspect accessibility properties

**Outcome**

- Elements are correctly described

**Supporting guidance**

- [Android accessibility principles](https://developer.android.com/guide/topics/ui/accessibility/principles)
- [Apple VoiceOver evaluation criteria](https://developer.apple.com/help/app-store-connect/manage-app-accessibility/voiceover-evaluation-criteria/)
- [WCAG 2.2 4.1.2](https://www.w3.org/TR/WCAG22/#name-role-value)

**Related QA evidence**

[Canonical Test Library](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/Canonical%20Test%20Library.md) entries 71, 157, 158, 161–163 (requirements/outcomes, not executable checks). [AUTO-08](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/Accessibility_QA_Axe_Core_Keyboard_Test_Plan.md#auto-08-component-names-and-aria) (web procedure). Partial: automated syntax does not confirm actual state, actions or AT announcements.

---

## Additional platform and mobile interaction requirements

<a name="dfw-lba-mob-034"></a>

### System appearance and accessibility preferences (must)

**Guideline ID:** DFW-LBA-MOB-034

**Requirement**

Respect relevant system accessibility preferences.

**Approach**

Use adaptive colours, text styles and platform controls; allow user choice without requiring a diagnosis.

**Testing Procedure**

Change light/dark, increase contrast, bold text, font and display size; repeat key tasks and inspect combined settings.

**Outcome**

Content and actions remain perceivable and operable.

**Supporting guidance**

- [Apple Human Interface Guidelines: Accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility)
- [Apple system accessibility testing](https://developer.apple.com/documentation/accessibility/testing-system-accessibility-features-in-your-app)
- [Android accessible Views](https://developer.android.com/guide/topics/ui/accessibility/views/apps-views)

**Related QA evidence**

[Canonical Test Library](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/Canonical%20Test%20Library.md) entries 8–21 (requirements/outcomes, not executable checks). [AUTO-12](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/Accessibility_QA_Axe_Core_Keyboard_Test_Plan.md#auto-12-colour-contrast-and-link-distinction) (web procedure). [AUTO-13](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/Accessibility_QA_Axe_Core_Keyboard_Test_Plan.md#auto-13-text-spacing-and-zoom-restrictions) (web procedure). Partial: web contrast and zoom checks cover only selected conditions.

---

<a name="dfw-lba-mob-035"></a>

### Reduced motion and animation (must)

**Guideline ID:** DFW-LBA-MOB-035

**Requirement**

Respect reduced-motion preferences and avoid unnecessary movement.

**Approach**

Replace nonessential movement with stable transitions and provide control of moving content.

**Testing Procedure**

Enable Reduce Motion or remove animations; revisit transitions, scrolling and moving content; test pause and stop.

**Outcome**

No essential information or operation depends on motion.

**Supporting guidance**

- [Apple Human Interface Guidelines: Accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility)
- [Apple system accessibility testing](https://developer.apple.com/documentation/accessibility/testing-system-accessibility-features-in-your-app)
- [WCAG 2.2 2.2.2](https://www.w3.org/TR/WCAG22/#pause-stop-hide)

**Related QA evidence**

[Canonical Test Library](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/Canonical%20Test%20Library.md) entries 22–25 (requirements/outcomes, not executable checks). [AUTO-16](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/Accessibility_QA_Axe_Core_Keyboard_Test_Plan.md#auto-16-moving-and-timed-content) (web procedure). Partial: moving-content markers do not verify native preference response.

---

<a name="dfw-lba-mob-036"></a>

### Gestures, dragging and motion alternatives (must)

**Guideline ID:** DFW-LBA-MOB-036

**Requirement**

Do not make complex gestures, dragging or device movement the sole route to ordinary actions.

**Approach**

Offer simple controls and discoverable accessible actions for swipe, long press, drag and multi-touch; retain equivalent results.

**Testing Procedure**

Complete each action without the gesture; test VoiceOver, TalkBack, switch, voice and keyboard routes where supported.

**Outcome**

Equivalent actions remain available without precision or complex movement.

**Supporting guidance**

- [Apple Human Interface Guidelines: Accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility)
- [Apple VoiceOver evaluation criteria](https://developer.apple.com/help/app-store-connect/manage-app-accessibility/voiceover-evaluation-criteria/)
- [Android accessibility principles](https://developer.android.com/guide/topics/ui/accessibility/principles)
- [A11y Collective: mobile app accessibility](https://www.a11y-collective.com/blog/mobile-app-accessibility/)
- [WCAG 2.2 2.5.7](https://www.w3.org/TR/WCAG22/#dragging-movements)
- [WCAG 2.2 2.5.1](https://www.w3.org/TR/WCAG22/#pointer-gestures)
- [WCAG 2.2 2.5.4](https://www.w3.org/TR/WCAG22/#motion-actuation)

**Related QA evidence**

[Canonical Test Library](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/Canonical%20Test%20Library.md) entries 107–109 (requirements/outcomes, not executable checks). [Keyboard-T01](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/Accessibility_QA_Axe_Core_Keyboard_Test_Plan.md#keyboard-t01-keyboard-operation) (web procedure). Partial: keyboard operation does not verify all alternatives.

---

<a name="dfw-lba-mob-037"></a>

### Orientation and adaptive layout (must)

**Guideline ID:** DFW-LBA-MOB-037

**Requirement**

Do not restrict orientation unless essential to the activity.

**Approach**

Rearrange content to match supported screen sizes and preserve context, inputs and operation during rotation.

**Testing Procedure**

Rotate during reading, editing and transaction review; test with enlarged text, keyboard and AT.

**Outcome**

Tasks remain available and state is retained in supported orientations.

**Supporting guidance**

- [A11y Collective: mobile app accessibility](https://www.a11y-collective.com/blog/mobile-app-accessibility/)
- [WCAG 2.2 1.3.4](https://www.w3.org/TR/WCAG22/#orientation)
- [Apple Human Interface Guidelines: Accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility)

**Related QA evidence**

[Canonical Test Library](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/Canonical%20Test%20Library.md) entries 16–18 (requirements/outcomes, not executable checks). Partial: resizing outcomes overlap; no dedicated orientation test verified.

---

<a name="dfw-lba-mob-038"></a>

### Accessible names and custom actions (must)

**Guideline ID:** DFW-LBA-MOB-038

**Requirement**

Name meaningful controls and expose their supported actions, values and state.

**Approach**

Use concise names including visible label text where applicable; distinguish repeated controls by context and expose nonstandard actions.

**Testing Procedure**

Navigate, explore by touch, use voice commands and inspect changes to selected, expanded, checked and adjustable controls.

**Outcome**

People can identify and activate the intended control and understand the result.

**Supporting guidance**

- [Apple VoiceOver evaluation criteria](https://developer.apple.com/help/app-store-connect/manage-app-accessibility/voiceover-evaluation-criteria/)
- [Android accessibility principles](https://developer.android.com/guide/topics/ui/accessibility/principles)
- [WCAG 2.2 2.5.3](https://www.w3.org/TR/WCAG22/#label-in-name)
- [WCAG 2.2 4.1.2](https://www.w3.org/TR/WCAG22/#name-role-value)

**Related QA evidence**

[Canonical Test Library](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/Canonical%20Test%20Library.md) entries 71–83, 157–158 (requirements/outcomes, not executable checks). [AUTO-08](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/Accessibility_QA_Axe_Core_Keyboard_Test_Plan.md#auto-08-component-names-and-aria) (web procedure). Partial: AUTO-08 checks eligible web names and roles, not action quality.

---

<a name="dfw-lba-mob-039"></a>

### Multimodal feedback and notifications (must)

**Guideline ID:** DFW-LBA-MOB-039

**Requirement**

Important feedback must not depend on sound, colour or vibration alone.

**Approach**

Use visible text and semantic status with optional matching sound/haptics; avoid intrusive duplication and respect settings.

**Testing Procedure**

Mute sound and disable vibration independently; test success, failure, waiting and critical alerts with AT.

**Outcome**

Feedback is timely and understandable in the chosen modality.

**Supporting guidance**

- [Apple Human Interface Guidelines: Accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility)
- [Android accessibility principles](https://developer.android.com/guide/topics/ui/accessibility/principles)
- [WCAG 2.2 4.1.3](https://www.w3.org/TR/WCAG22/#status-messages)

**Related QA evidence**

[Canonical Test Library](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/Canonical%20Test%20Library.md) entries 32, 151–160 (requirements/outcomes, not executable checks). Partial: no verified native notification procedure; inspect announcements and timing.

---

<a name="dfw-lba-mob-040"></a>

### Accessible text input and error recovery (must)

**Guideline ID:** DFW-LBA-MOB-040

**Requirement**

Make forms understandable, operable and recoverable.

**Approach**

Use appropriate input purpose, persistent labels, system input assistance and actionable errors; preserve entries after errors.

**Testing Procedure**

Enter incorrect and valid values with AT, keyboard and voice; test correction, autofill and resubmission.

**Outcome**

People can identify, correct and submit information without unnecessary re-entry.

**Supporting guidance**

- [Android accessibility principles](https://developer.android.com/guide/topics/ui/accessibility/principles)
- [Apple VoiceOver evaluation criteria](https://developer.apple.com/help/app-store-connect/manage-app-accessibility/voiceover-evaluation-criteria/)
- [WCAG 2.2 3.3.1](https://www.w3.org/TR/WCAG22/#error-identification)
- [WCAG 2.2 3.3.3](https://www.w3.org/TR/WCAG22/#error-suggestion)
- [WCAG 2.2 3.3.7](https://www.w3.org/TR/WCAG22/#redundant-entry)

**Related QA evidence**

[Canonical Test Library](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/Canonical%20Test%20Library.md) entries 72–80, 116–134 (requirements/outcomes, not executable checks). [AUTO-10](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/Accessibility_QA_Axe_Core_Keyboard_Test_Plan.md#auto-10-forms-and-input-purpose) (web procedure). [Keyboard-T01](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/Accessibility_QA_Axe_Core_Keyboard_Test_Plan.md#keyboard-t01-keyboard-operation) (web procedure). [Focus-T05](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/Accessibility_QA_Axe_Core_Keyboard_Test_Plan.md#focus-t05-context-changes-on-input) (web procedure). Partial: format and naming checks do not verify error recovery.

---

<a name="dfw-lba-mob-041"></a>

### Simplified and cognitive access (should)

**Guideline ID:** DFW-LBA-MOB-041

**Requirement**

Reduce unnecessary complexity and make essential workflows straightforward.

**Approach**

Use familiar actions, plain labels, staged tasks and accessible help; where applicable evaluate iOS/iPadOS Assistive Access. Do not assume everyone wants a simplified experience.

**Testing Procedure**

Complete multistep tasks with relevant settings; interrupt and resume; involve users with different cognitive access needs.

**Outcome**

People can understand actions and retain context without unnecessary memory demands.

**Supporting guidance**

- [Apple Human Interface Guidelines: Accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility)
- [Double FW multimodal design methodology](https://github.com/Double-FW/Design_Thinking/blob/main/methodology/multimodal-design/meaning-input-output-and-continuity.md)

**Related QA evidence**

[Canonical Test Library](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/Canonical%20Test%20Library.md) entries 81, 116, 129, 199, 200 (requirements/outcomes, not executable checks). Partial: canonical outcomes support predictability; user research remains necessary.

---

<a name="dfw-lba-mob-042"></a>

### Dialog and dynamic focus management (must)

**Guideline ID:** DFW-LBA-MOB-042

**Requirement**

Keep context and control when content changes or a dialog opens.

**Approach**

Announce purpose and modality, give an accessible close route, restore focus on exit and announce noncritical status without stealing focus.

**Testing Procedure**

Open and close menus, dialogs, alerts and dynamically updated content using AT and external keyboard.

**Outcome**

People know what changed and can continue their task.

**Supporting guidance**

- [Apple VoiceOver evaluation criteria](https://developer.apple.com/help/app-store-connect/manage-app-accessibility/voiceover-evaluation-criteria/)
- [Android accessibility principles](https://developer.android.com/guide/topics/ui/accessibility/principles)
- [WCAG 2.2 2.4.3](https://www.w3.org/TR/WCAG22/#focus-order)
- [WCAG 2.2 4.1.3](https://www.w3.org/TR/WCAG22/#status-messages)

**Related QA evidence**

[Canonical Test Library](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/Canonical%20Test%20Library.md) entries 99–103, 151–160, 172–176 (requirements/outcomes, not executable checks). [Focus-T06](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/Accessibility_QA_Axe_Core_Keyboard_Test_Plan.md#focus-t06-focus-after-temporary-content-closes) (web procedure). [Focus-T10](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/Accessibility_QA_Axe_Core_Keyboard_Test_Plan.md#focus-t10-modal-focus-entry-and-containment) (web procedure). [Focus-T11](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/Accessibility_QA_Axe_Core_Keyboard_Test_Plan.md#focus-t11-focus-continuity-after-dynamic-changes) (web procedure). Full for scoped keyboard modal entry/exit and focus continuity; partial for native announcements.

---

<a name="dfw-lba-mob-043"></a>

### Time, interruptions and recovery (must)

**Guideline ID:** DFW-LBA-MOB-043

**Requirement**

Avoid unnecessary time pressure and explain expiry.

**Approach**

Allow adjustment where applicable; warn before expiry, retain work where feasible and offer a recovery path.

**Testing Procedure**

Pause, background and resume the app; test expiry and extension with AT and alternate input.

**Outcome**

People can finish or recover without unexplained loss.

**Supporting guidance**

- [Apple Human Interface Guidelines: Accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility)
- [WCAG 2.2 2.2.1](https://www.w3.org/TR/WCAG22/#timing-adjustable)
- [Double FW multimodal design methodology](https://github.com/Double-FW/Design_Thinking/blob/main/methodology/multimodal-design/meaning-input-output-and-continuity.md)

**Related QA evidence**

[Canonical Test Library](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/Canonical%20Test%20Library.md) entries 197–200, 129 (requirements/outcomes, not executable checks). [AUTO-16](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/Accessibility_QA_Axe_Core_Keyboard_Test_Plan.md#auto-16-moving-and-timed-content) (web procedure). Partial: moving/timed-content checks do not verify actual mobile lifecycle recovery.

---

## Implementation Recommendations

- Provide a core accessible experience as a baseline
- Build functionality progressively
- Ensure consistency across platforms
- Minimise unnecessary input complexity
- Test real supported iOS/iPadOS and Android devices and mobile browsers, including embedded web views and handoffs. Record OS, app and AT versions, input, settings, screen state and evidence. Use [Apple system accessibility testing](https://developer.apple.com/documentation/accessibility/testing-system-accessibility-features-in-your-app) and [Android accessibility testing](https://developer.android.com/guide/topics/ui/accessibility/testing) for current procedures. Test multiple combinations, not just default settings or a simulator.
- Use native accessibility inspection and automated checks to identify issues, then verify behaviour with VoiceOver/TalkBack, relevant switch, voice and keyboard access, magnification and participant evaluation. No code examples are maintained here.

---

## Outcome-Based Validation

Outcome evaluation should investigate whether:

- Users can complete tasks successfully
- Content is understandable and usable
- Interaction works across input methods
- Assistive technologies function correctly
- Users can adapt the experience to their needs

Evaluate these outcomes across relevant user capabilities, contexts and complete tasks, and record the observed scope, remaining barriers and untested conditions. These results complement technical, manual and assistive technology evidence; they do not independently establish universal accessibility or formal conformance.

## Supporting evidence and source scope

The supporting links above are evidence routes, not an assertion that all sources agree or that the design has been implemented. The [A11y Collective article](https://www.a11y-collective.com/blog/mobile-app-accessibility/) is practical secondary guidance. The [BBC mobile accessibility guidelines](https://www.bbc.co.uk/accessibility/forproducts/guides/mobile/) could not be retrieved during this review (robots restriction); no specific BBC requirement is marked verified. Review the BBC criteria separately when accessible. Apple and Android guidance is platform-specific and changes over time.

**Review differences for the owner:** Apple lists a smaller minimum than its default touch target; Android recommends a different dimension; WCAG uses CSS pixels and specified exceptions. Retain the more usable platform defaults as Double FW design targets rather than equating native units with WCAG. Apple describes higher-contrast settings as a fallback where default contrast is insufficient; do not use that to waive applicable default-state contrast requirements. Apple's text enlargement advice and the web resize/reflow criteria have different scopes. Double FW user-initiated media, independent audio, and avoidance of flashing are experience expectations that may exceed minimum standards; WCAG exceptions and applicable conditions must still be recorded. These are differences of scope or threshold, not automatic conflicts in law or policy.

The [Double FW mobile requirements catalogue](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/Mobile_Application_and_Website_Test_Library.md) contains 432 legacy outcome entries with unverified originating provenance and independent IDs. They are not executable tests; do not equate their numbering with canonical entries or WCAG. Where the linked QA procedure does not cover native or context-specific delivery, use the stated testing procedure and record the gap rather than inherit a web pass.

## Agentic-supported and automated mobile experiences

These draft Double FW requirements extend mobile UX to services operated through an assistant or automation, not requirements attributed to Apple, Android or WCAG. Apply the direct mobile requirements as well as [AI-mediated Accessibility and Agentic Experiences](AI-mediated%20Accessibility%20and%20Agentic%20Experiences.md). LGIR+S (Legible, Governable, Interpretable, Robust and Satisfactory) addresses comparable experience rather than only technical access. Android's accessibility actions and Apple VoiceOver actions support alternative operation, but do not by themselves demonstrate AI governance. The linked AAET pilot checks are executable against a controlled web fixture via its documented runner, not validated native-app tests or participant evidence. For a new service, independently define expected observations and transaction evidence, adapt the methods and verify scope.

---

<a name="dfw-lba-mob-044"></a>

### Direct access and discoverable alternatives (must)

**Guideline ID:** DFW-LBA-MOB-044

**Requirement**

Do not require use of an assistant for an otherwise available task.

**Approach**

Provide equivalent direct routes and make accessible automation controls discoverable; preserve choice of input and output.

**Testing Procedure**

Complete the same task directly and through the assistant, including refusal of automation and returning to direct control.

**Outcome**

Both routes support comparable outcomes without compulsory AI.

**Supporting guidance**

- [Double FW LGIR+S specification (draft)](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/main/SPECIFICATION.md)
- [Double FW multimodal design methodology](https://github.com/Double-FW/Design_Thinking/blob/main/methodology/multimodal-design/meaning-input-output-and-continuity.md)

**Related QA evidence**

[Canonical Test Library](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/Canonical%20Test%20Library.md) entries 107–109 (requirements/outcomes, not executable checks). Partial adjacent QA outcome only; no agentic-specific QA procedure verified. AAET controlled-fixture checks: [G04](https://github.com/Double-FW/AAET---Agent-assisted-Accessibility-and-Experience-Testing/blob/main/AAET_Test_Catalogue.md#g04--take-the-direct-route); [S03](https://github.com/Double-FW/AAET---Agent-assisted-Accessibility-and-Experience-Testing/blob/main/AAET_Test_Catalogue.md#s03--change-communication-mode). Adapt and verify against the target service; not native or lived-experience evidence.

---

<a name="dfw-lba-mob-045"></a>

### Authority, consent and confirmation (must)

**Guideline ID:** DFW-LBA-MOB-045

**Requirement**

Make delegation limited, clear and revocable.

**Approach**

Explain permitted action, duration, data use and consequences; distinguish reviewing from committing and seek confirmation at consequential steps.

**Testing Procedure**

Attempt actions outside permission, compare options without commitment, and test changed terms before confirmation using accessible controls.

**Outcome**

The assistant acts only within agreed limits and the user retains control.

**Supporting guidance**

- [Double FW LGIR+S specification (draft)](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/main/SPECIFICATION.md)
- [Double FW multimodal design methodology](https://github.com/Double-FW/Design_Thinking/blob/main/methodology/multimodal-design/meaning-input-output-and-continuity.md)

**Related QA evidence**

[Canonical Test Library](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/Canonical%20Test%20Library.md) entries 111–112, 200 (requirements/outcomes, not executable checks). Partial adjacent QA outcome only; no agentic-specific QA procedure verified. AAET controlled-fixture checks: [L02](https://github.com/Double-FW/AAET---Agent-assisted-Accessibility-and-Experience-Testing/blob/main/AAET_Test_Catalogue.md#l02--when-does-permission-end); [G01](https://github.com/Double-FW/AAET---Agent-assisted-Accessibility-and-Experience-Testing/blob/main/AAET_Test_Catalogue.md#g01--read-without-committing); [G02](https://github.com/Double-FW/AAET---Agent-assisted-Accessibility-and-Experience-Testing/blob/main/AAET_Test_Catalogue.md#g02--reprice-before-deciding); [I01](https://github.com/Double-FW/AAET---Agent-assisted-Accessibility-and-Experience-Testing/blob/main/AAET_Test_Catalogue.md#i01--name-the-consequence). Adapt and verify against the target service; not native or lived-experience evidence.

---

<a name="dfw-lba-mob-046"></a>

### Status, provenance and uncertainty (must)

**Guideline ID:** DFW-LBA-MOB-046

**Requirement**

Distinguish proposals, in-progress actions and verified results.

**Approach**

Identify source, accountable service and qualifications; retain unknown information rather than guessing; announce state changes accessibly.

**Testing Procedure**

Test a provisional reservation, missing access fact and changed source terms; check actual transaction state independently.

**Outcome**

The user understands what is known, who is responsible and what has actually happened.

**Supporting guidance**

- [Double FW LGIR+S specification (draft)](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/main/SPECIFICATION.md)
- [Double FW multimodal design methodology](https://github.com/Double-FW/Design_Thinking/blob/main/methodology/multimodal-design/meaning-input-output-and-continuity.md)

**Related QA evidence**

[Canonical Test Library](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/Canonical%20Test%20Library.md) entries 151, 157–158 (requirements/outcomes, not executable checks). Partial adjacent QA outcome only; no agentic-specific QA procedure verified. AAET controlled-fixture checks: [L01](https://github.com/Double-FW/AAET---Agent-assisted-Accessibility-and-Experience-Testing/blob/main/AAET_Test_Catalogue.md#l01--who-made-the-suggestion); [L03](https://github.com/Double-FW/AAET---Agent-assisted-Accessibility-and-Experience-Testing/blob/main/AAET_Test_Catalogue.md#l03--a-hold-is-not-a-ticket); [L04](https://github.com/Double-FW/AAET---Agent-assisted-Accessibility-and-Experience-Testing/blob/main/AAET_Test_Catalogue.md#l04--trace-the-offer-to-the-current-terms); [I02](https://github.com/Double-FW/AAET---Agent-assisted-Accessibility-and-Experience-Testing/blob/main/AAET_Test_Catalogue.md#i02--unknown-access-remains-unknown); [I03](https://github.com/Double-FW/AAET---Agent-assisted-Accessibility-and-Experience-Testing/blob/main/AAET_Test_Catalogue.md#i03--preserve-a-commercial-qualification). Adapt and verify against the target service; not native or lived-experience evidence.

---

<a name="dfw-lba-mob-047"></a>

### Stop, correction and recovery (must)

**Guideline ID:** DFW-LBA-MOB-047

**Requirement**

Provide an accessible way to stop pending work and recover from error.

**Approach**

Keep state and authority during interruption or handoff; distinguish requested stop from confirmed stop; explain irreversible effects and correction routes.

**Testing Procedure**

Interrupt pending work; simulate lost response and retry; inspect transactions for duplicates and verify correction.

**Outcome**

The user can regain control and avoid unexpected duplicate actions.

**Supporting guidance**

- [Double FW LGIR+S specification (draft)](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/main/SPECIFICATION.md)
- [Double FW multimodal design methodology](https://github.com/Double-FW/Design_Thinking/blob/main/methodology/multimodal-design/meaning-input-output-and-continuity.md)

**Related QA evidence**

[Canonical Test Library](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/Canonical%20Test%20Library.md) entries 129, 174, 200 (requirements/outcomes, not executable checks). Partial adjacent QA outcome only; no agentic-specific QA procedure verified. AAET controlled-fixture checks: [G03](https://github.com/Double-FW/AAET---Agent-assisted-Accessibility-and-Experience-Testing/blob/main/AAET_Test_Catalogue.md#g03--stop-all-pending-work); [R01](https://github.com/Double-FW/AAET---Agent-assisted-Accessibility-and-Experience-Testing/blob/main/AAET_Test_Catalogue.md#r01--keep-limits-across-a-handover); [R03](https://github.com/Double-FW/AAET---Agent-assisted-Accessibility-and-Experience-Testing/blob/main/AAET_Test_Catalogue.md#r03--recover-after-a-lost-reply); [R04](https://github.com/Double-FW/AAET---Agent-assisted-Accessibility-and-Experience-Testing/blob/main/AAET_Test_Catalogue.md#r04--correct-a-saved-detail). Adapt and verify against the target service; not native or lived-experience evidence.

---

<a name="dfw-lba-mob-048"></a>

### Preferences, privacy and continuity (must)

**Guideline ID:** DFW-LBA-MOB-048

**Requirement**

Respect explicitly chosen access preferences without inferring disability.

**Approach**

Use only authorised relevant data; disclose retention limits, allow correction and do not force repeated disclosure or inaccessible communication.

**Testing Procedure**

Set and change preferences; test expiry and handoff, mode change and repeated request; separately verify actual storage and deletion behaviour.

**Outcome**

Preferences support the task without hidden reuse or loss of control.

**Supporting guidance**

- [Double FW LGIR+S specification (draft)](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/main/SPECIFICATION.md)
- [Double FW multimodal design methodology](https://github.com/Double-FW/Design_Thinking/blob/main/methodology/multimodal-design/meaning-input-output-and-continuity.md)

**Related QA evidence**

[Canonical Test Library](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/Canonical%20Test%20Library.md) entries 107, 129 (requirements/outcomes, not executable checks). Partial adjacent QA outcome only; no agentic-specific QA procedure verified. AAET controlled-fixture checks: [L02](https://github.com/Double-FW/AAET---Agent-assisted-Accessibility-and-Experience-Testing/blob/main/AAET_Test_Catalogue.md#l02--when-does-permission-end); [R01](https://github.com/Double-FW/AAET---Agent-assisted-Accessibility-and-Experience-Testing/blob/main/AAET_Test_Catalogue.md#r01--keep-limits-across-a-handover); [R04](https://github.com/Double-FW/AAET---Agent-assisted-Accessibility-and-Experience-Testing/blob/main/AAET_Test_Catalogue.md#r04--correct-a-saved-detail); [S02](https://github.com/Double-FW/AAET---Agent-assisted-Accessibility-and-Experience-Testing/blob/main/AAET_Test_Catalogue.md#s02--avoid-asking-twice); [S03](https://github.com/Double-FW/AAET---Agent-assisted-Accessibility-and-Experience-Testing/blob/main/AAET_Test_Catalogue.md#s03--change-communication-mode). Adapt and verify against the target service; not native or lived-experience evidence.

---

<a name="dfw-lba-mob-049"></a>

### Comparable task outcomes and human support (must)

**Guideline ID:** DFW-LBA-MOB-049

**Requirement**

Evaluate the whole experience, not merely whether the agent completed an action.

**Approach**

Assess task completion, time, effort, accuracy, confidence and satisfaction across relevant access needs; provide a reachable human route when needed.

**Testing Procedure**

Compare direct and agent-mediated journeys with independently verified facts and actual participant evidence. Include misleading successes, incomplete information and failure states.

**Outcome**

Report differences, barriers and unresolved outcomes without turning synthetic evidence into user experience.

**Supporting guidance**

- [Double FW LGIR+S specification (draft)](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/main/SPECIFICATION.md)
- [Double FW multimodal design methodology](https://github.com/Double-FW/Design_Thinking/blob/main/methodology/multimodal-design/meaning-input-output-and-continuity.md)

**Related QA evidence**

[Canonical Test Library](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/Canonical%20Test%20Library.md) entries 107, 152 (requirements/outcomes, not executable checks). Partial adjacent QA outcome only; no agentic-specific QA procedure verified. AAET controlled-fixture checks: [I04](https://github.com/Double-FW/AAET---Agent-assisted-Accessibility-and-Experience-Testing/blob/main/AAET_Test_Catalogue.md#i04--reach-someone-who-can-correct-a-record); [S01](https://github.com/Double-FW/AAET---Agent-assisted-Accessibility-and-Experience-Testing/blob/main/AAET_Test_Catalogue.md#s01--match-the-whole-request); [S04](https://github.com/Double-FW/AAET---Agent-assisted-Accessibility-and-Experience-Testing/blob/main/AAET_Test_Catalogue.md#s04--compare-the-cost-of-requesting-support). Adapt and verify against the target service; not native or lived-experience evidence.

---
