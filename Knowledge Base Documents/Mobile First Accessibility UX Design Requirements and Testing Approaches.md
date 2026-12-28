# Mobile First UX Design Requirements and Testing Approaches

---

This is draft mobile UX and test-planning guidance, not an independent conformance standard. The must/should labels express proposed design expectations in this guide; verify applicable requirements, platform behaviour, test conditions and exceptions separately. A checked item is scoped evidence, not confirmation of accessibility across all users or contexts. Use [Accessibility Testing, Evaluation and Assurance](Accessibility%20Testing%2C%20Evaluation%20and%20Assurance.md) for the distinction between test evidence, experience and formal conclusions. The detailed standards and platform comparison is deferred to the dedicated mobile review.

## Foundational Principles

Accessible mobile applications and websites must be designed and developed using approaches that ensure compatibility, predictability, and inclusivity across different user needs and technologies.

### Use platform and web standards as intended  
Applications and websites must follow platform and web standards in their intended way. Deviating from standard implementation introduces risk, particularly for users who depend on platform-level accessibility features such as screen readers, magnification, or alternative input systems.

### Use standard interface controls where possible  
Standard interface controls inherently include accessibility semantics, behaviours, and compatibility with assistive technologies. Custom controls often fail to replicate these fully, which can result in reduced usability or complete inaccessibility.

### Support platform accessibility  
All functionality and content must work alongside native accessibility features rather than overriding or disabling them. Users may rely on multiple accessibility features simultaneously, and systems must support this flexibility.

### Support multiple modes of interaction  
Users must be able to interact with content using different input methods, including touch, keyboard, voice, and assistive technologies. No single method should be required to complete an action.

---

## Audio and Video

### Alternatives for audio and visual content (must)  
All audio and visual media must include alternative formats such as subtitles, transcripts, audio description, or equivalent representations. These alternatives ensure that users who cannot perceive one modality can still access the same information.

**Approach**  
Provide equivalent information across multiple modalities. Ensure synchronisation between media and its alternatives.

**Testing Procedure**  
- Identify media containing meaningful audio or visual information  
- Verify that audio content is supported by synchronised subtitles  
- Verify that visual content is described via audio or text  

**Outcome**  
- Subtitles or captions are present and synchronised  
- Visual information is described or otherwise accessible  

---

### Autoplay (must not)  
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

---

### Metadata (should)  
Media should include descriptive metadata such as duration, format, and availability of alternative versions.

**Approach**  
Provide clear descriptive information to support user decision-making and navigation.

**Testing Procedure**  
- Inspect media metadata  
- Verify presence of descriptive information  

**Outcome**  
- Metadata is present and accurate  

---

### Volume control (should)  
Users should be able to independently control different audio layers.

**Approach**  
Separate audio channels where possible to allow selective adjustment.

**Testing Procedure**  
- Identify media with multiple audio layers  
- Verify independent control  

**Outcome**  
- Users can adjust or mute different audio components  

---

### Audio conflict (should not)  
Media audio must not interfere with assistive technology output.

**Approach**  
Ensure that audio from media does not overlap or obscure assistive technology speech.

**Testing Procedure**  
- Enable assistive technology  
- Play media  
- Verify clarity of assistive output  

**Outcome**  
- Assistive technology remains clearly audible  

---

## Design Requirements

### Colour contrast (must)  
Text and visual elements must have sufficient contrast with their background.

**Approach**  
Ensure visual clarity across different environments and user needs.

**Testing Procedure**  
- Identify text and visual elements  
- Measure contrast between foreground and background  

**Outcome**  
- Text is readable under normal conditions  

---

### Colour and meaning (must not)  
Colour must not be the only method of conveying meaning.

**Approach**  
Provide additional indicators such as text, icons, or patterns.

**Testing Procedure**  
- Identify uses of colour to convey meaning  
- Verify alternative indicators exist  

**Outcome**  
- Meaning is conveyed without reliance on colour alone  

---

### Styling and readability (must)  
Content must remain usable when styling is removed or unsupported.

**Approach**  
Separate structure from presentation and ensure content remains functional.

**Testing Procedure**  
- Remove or disable styling  
- Verify content usability  

**Outcome**  
- Content remains readable and functional  

---

### Touch target size (must)  
Interactive elements must be large enough for accurate interaction.

**Approach**  
Design targets to accommodate limited precision and motor control.

**Testing Procedure**  
- Identify all interactive elements  
- Verify size meets minimum requirements  

**Outcome**  
- All targets are large enough to interact with comfortably  

---

### Spacing (should)  
Interactive elements should have sufficient inactive space around them.

**Approach**  
Reduce accidental activation by separating controls.

**Testing Procedure**  
- Inspect spacing between controls  

**Outcome**  
- Controls do not overlap or touch  

---

### Content resizing (must)  
Users must be able to adjust text size and interface scaling.

**Approach**  
Support system-level scaling and responsive layouts.

**Testing Procedure**  
- Increase text size  
- Zoom interface  
- Verify usability  

**Outcome**  
- Content remains accessible and usable  

---

### Actionable elements (must)  
Interactive elements must be clearly distinguishable.

**Approach**  
Use visual and semantic cues to indicate interactivity.

**Testing Procedure**  
- Identify actionable elements  
- Verify visual and assistive clarity  

**Outcome**  
- Users can distinguish actionable elements  

---

### Visible focus (must)  
Focused elements must have a clear visual indication.

**Approach**  
Provide consistent focus styling across interaction modes.

**Testing Procedure**  
- Navigate through elements  
- Observe focus indicators  

**Outcome**  
- Focus is always visible and distinguishable  

---

### Consistency (should)  
Interfaces should behave consistently.

**Approach**  
Maintain consistent layout, behaviour, and terminology.

**Testing Procedure**  
- Compare repeated patterns across screens  

**Outcome**  
- Patterns behave predictably  

---

### Choice (must)  
Multiple interaction methods must be available.

**Approach**  
Support touch, keyboard, voice, and assistive inputs.

**Testing Procedure**  
- Attempt interaction using different input methods  

**Outcome**  
- Multiple interaction methods are supported  

---

### Adjustability (should)  
Users should be able to adjust experience based on ability and preference.

**Approach**  
Provide settings for difficulty, speed, visual and audio preferences.

**Testing Procedure**  
- Identify adjustable settings  
- Verify functionality  

**Outcome**  
- Users can customise their experience  

---

### Flicker (must not)  
Content must not flash more than three times per second.

**Approach**  
Avoid visual patterns that may trigger adverse reactions.

**Testing Procedure**  
- Identify flashing content  
- Measure frequency  

**Outcome**  
- Assess against the applicable flashing requirements using an appropriate method; a warning or playback control is not evidence that flashing content satisfies those requirements. Do not claim safety from a frequency check alone.

---

## Editorial and Content

### Consistent labelling (should)  
Labels must be consistent across the system.

**Approach**  
Use shared terminology and naming conventions.

**Testing Procedure**  
- Compare repeated elements  

**Outcome**  
- Labels are consistent  

---

### Indicating language (must)  
The language must be specified and changes indicated.

**Approach**  
Ensure correct pronunciation and comprehension.

**Testing Procedure**  
- Verify language settings  
- Check multilingual content  

**Outcome**  
- Language is correctly identified and applied  

---

### Instructions (should)  
Clear instructions should support user interaction.

**Approach**  
Provide concise, accessible guidance when needed.

**Testing Procedure**  
- Identify interactive elements  
- Verify presence of instructions  

**Outcome**  
- Users understand how to interact  

---

## Focus and Navigation

### Focusable elements (must)  
All interactive elements must be focusable.

**Approach**  
Ensure accessibility across all input methods.

**Testing Procedure**  
- Navigate using assistive technologies  

**Outcome**  
- All interactive elements can be focused  

---

### Keyboard trap (must not)  
Users must be able to move focus freely.

**Approach**  
Ensure no component traps focus.

**Testing Procedure**  
- Navigate into and out of components  

**Outcome**  
- Focus is never trapped  

---

### Content order (must)  
Content must follow a logical sequence.

**Approach**  
Align reading order with logical structure.

**Testing Procedure**  
- Navigate sequentially  

**Outcome**  
- Content is presented logically  

---

### Focus order (must)  
Interactive elements must follow a meaningful sequence.

**Approach**  
Ensure navigation order matches user expectations.

**Testing Procedure**  
- Tab or swipe through elements  

**Outcome**  
- Navigation order is logical  

---

## Structural Requirements

### Headings and structure (must)  
Content must follow a clear hierarchical structure.

**Approach**  
Use headings and grouping to organise content.

**Testing Procedure**  
- Inspect structure  

**Outcome**  
- Structure supports comprehension  

---

### Grouped elements (must)  
Related elements must be programmatically grouped.

**Approach**  
Ensure logical relationships are preserved.

**Testing Procedure**  
- Inspect grouped components  

**Outcome**  
- Elements are grouped correctly  

---

## Text Equivalents

### Alternatives for non-text content (must)  
Non-text content must have equivalent descriptions.

**Approach**  
Provide meaningful alternatives reflecting purpose.

**Testing Procedure**  
- Identify non-text elements  
- Verify alternatives  

**Outcome**  
- Alternatives convey intent  

---

### Decorative content (must)  
Decorative elements must be ignored by assistive technologies.

**Approach**  
Remove non-essential content from accessibility layers.

**Testing Procedure**  
- Inspect decorative elements  

**Outcome**  
- Decorative elements are hidden  

---

### Roles, traits and properties (must)  
Elements must expose correct semantic information.

**Approach**  
Ensure all elements communicate purpose and state.

**Testing Procedure**  
- Inspect accessibility properties  

**Outcome**  
- Elements are correctly described  

---

## Implementation Recommendations

- Provide a core accessible experience as a baseline  
- Build functionality progressively  
- Ensure consistency across platforms  
- Minimise unnecessary input complexity  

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

[Double FW mobile application and website test catalogue](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/Mobile_Application_and_Website_Test_Library.md) is a related 432-entry catalogue with explicitly unverified originating provenance and independent IDs; it cannot establish standards provenance or count as executable procedures without further work. [W3C: Mobile Accessibility](https://www.w3.org/WAI/standards-guidelines/mobile/) explains W3C’s mobile standards and in-progress mobile-specific guidance. [Design Thinking: meaning, input, output and continuity](https://github.com/Double-FW/Design_Thinking/blob/main/methodology/multimodal-design/meaning-input-output-and-continuity.md) gives the Double FW modality approach. These are source routes only; the dedicated Phase 4 review must establish exact Apple, Google, W3C, BBC and A11y Collective requirements, scope and methods.
