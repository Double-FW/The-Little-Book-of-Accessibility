---
title: Cognitive Design Principles
description: Design for comprehension, recognition, predictability, control and cognitive
  demands.
document_type: cognitive design guidance
language: en-GB
status: unknown
document_id: DFW-LBA-DOC-006
canonical_repository: Double-FW/The-Little-Book-of-Accessibility
canonical_path: Knowledge Base Documents/Cognitive Design Principles.md
canonical_url: https://github.com/Double-FW/The-Little-Book-of-Accessibility/blob/main/Knowledge%20Base%20Documents/Cognitive%20Design%20Principles.md
metadata_revision: '2026-12-29'
repository_license: MIT
rag_source_id: S006
review:
  approval_status: unknown
license: NOASSERTION
---

# Cognitive Design Principles

Cognitive design as a practice came out of studies in user interaction with consumer products in the 1970s, and by the 80s their use was commonplace in the product design industry. Parts of these principles have transferred into the digital space as “Usability Heuristics” but they have an issue. They are like all the other principal frameworks; they may not sufficiently account for the diversity of cognitive needs and contexts. Why? Because they predate the recent upsurge in interest and appreciation of neurodiversity within user groups.

## Standard Elements

Many user errors are actually caused by design inconsistencies in how things work, so ensure that similar elements work the same way. Standard design patterns help prevent errors which is why design systems, design conventions, and web standards are so important.

Users should not have to re-learn the interactions of common tasks locally when they have already learned them universally.

Maintain consistency of interaction and meaning across relevant sensory routes, without requiring every person to use both audio and visual output.

## Affordances and Signifiers

An affordance is an action a person can perform with an element in a particular context. A signifier is a perceivable cue that helps the person discover that action. The action and the cue are related but distinct.

Signifiers are icons, labels, colours or sounds that define how and where actions are to be performed. A signifier suggests what can be done; it may need a label, context or feedback to make the result clear.

For example, a button affords submitting a form; its visible and accessible label signifies that action, and a confirmation tells the person what happened. Evaluate all three across relevant modes.

The concept of both affordances and Signifiers are closely related to that of a standard, but much less consciously determined. Whereas a standard is a formal agreement to eliminate inconsistencies, affordances and signifiers can also be based on an informal convention that has evolved through time.

There should always be a strong relationship between the perception of the need to take any action and the action itself.

## Simplicity

There is such a thing as too much information and this can either be an issue of volume, or information provided in too complex a fashion. In general, visual and UX design best practice strives to simplify both presentation and interactions.

Clutter can divide attention and increase cognitive effort, affecting task performance. Evaluate in context; removing useful structure, labels or choice can also increase effort.

## Clear Communication

Another common problem is caused by a user not being able to identify or interpret a message.

There are issues in presenting clear images and messages: **noticeable, distinguishable, and interpretable**.

Important messages must be **noticeable**. They should contrast with their surroundings and be given appropriate priority.

Important messages should be **distinguishable** from surrounding information. Unrelated messages should be easy to distinguish from one another, so the degree of their relationship is clear.

All messages should be **interpretable**. An example of one type of issue is avoiding the use of characters that look alike e.g. 1lI, B8, QOCD, and try to break up long strings in phone numbers e.g. (000) 000–0000

Interpretation is key when displaying errors. The technical information is important but non-technical advice should also be included so the user knows what they should do to resolve the issue.

Choose an accessible typeface too… not one that says it is “accessible”.

## Redundancies

Sometimes one message or mode of interaction is insufficient. Because mistakes are easy to make and humans have many limitations, it is important to consider the provision of the same information in more than one way and in more than one place. If the user misses or cannot access one cue, they pick up on another.

This can sometimes mean there is duplication of effort (consumption or interaction) on behalf of the user and this needs to be considered by the designer against any risk of error.

Redundancy is not just information but also interaction modes such as point, speak, touch or tab that are cognitively more accessible to different users.

Every system needs the flexibility to support the needs of both novice and expert users, but flexibility should also extend to users with different cognitive requirements such as styles of learning, communication and control.

## Patterns

Humans can be pretty good at spotting and grasping the purpose of patterns. Information presented as a pattern can be understood quickly and accurately whereas if there is no obvious structure or hierarchy people can become confused. In this way grouping information, content, or controls in related outcomes, subjects or functions aids user engagement. Similarly, placing elements in patterns or in a specific context will help indicate to the user what to do.

Patterns enable people to learn, relate and engage as their comprehension is built upon all previous interactions with particular products or services.

## Recognition Rather than Recall

Most users can build up a mental map and understanding of a system to enable them to use it ever more efficiently however people vary in memory, attention and recall, including across contexts and interruptions. Make objects, actions, and options obvious and persistent so the user is not dependent on having to remember information unnecessarily. Help and instruction should be easily identifiable, contextual and easily retrievable, Offer contextual help when useful, without diagnosing the person, making assumptions about their needs or advancing without their control.

## Variable Stimuli and the Pop-Out Effect

Important changes may need a distinguishable cue, while repeated low-value notifications can become easy to overlook. Investigate attention and interruption in context; novelty is not a universal solution.

Terms and Conditions or warnings are notorious for being overlooked since they quickly become part of the background and simply are not noticed. This filtration process is something that is generally seen as a benefit as it is a sign that people are developing strategies from ongoing interactions however in some instances it is important to avoid excessive use of a single way of presenting information, especially when it comes to user commitment or safety.

This is also important to consider when introducing a new proposition or an extension to the provision of an existing service. Unearthing and exposing underused functionality that adds benefit to a user is also important if people bypass something that could be of use to them later.

## Feedback and Notification

As a general rule the sooner and clearer feedback is given, the easier it is to determine if an error has been made or not.

The total absence of feedback prevents a user from knowing if an action has been successful and if a mistake has been made. It also greatly increases the likelihood that user error will be repeated.

As products and platforms can have multiple background applications running, notifications have become a key part of any user experience. Provide equivalent perceivable feedback through appropriate supported channels, with user control over channel and persistence where available. Do not force visual, audible and haptic output simultaneously; avoid duplicate announcements and competing speech.

Notifications shouldn’t compete with each other for attention but instead should uniquely identify themselves in each communication mode.

## User Control and Choice

Products should always be designed in a way that enables users to choose how they control the interface and what mode they wish to consume content.

From a control perspective, support relevant input approaches such as pointing, keyboard, touch, switch or voice control, with equivalent ways to complete tasks. From an output perspective, make meaningful information available through appropriate alternative sensory routes, including accessible text, audio, captions or Braille via compatible technology. Do not require every platform to implement the same modes or force people to consume all channels simultaneously. Preserve meaningful choice and configurability in complex interactions such as games. Use the [multimodal design guide](Multimodal_Digital_Product_and_Service_Design_Guidance.md) for pathway design and evaluation.

## Supporting evidence and source scope

[Cognitive UX Design: principles](https://github.com/Double-FW/Cognitive-UX-Design/blob/main/Cognitive%20Design%20Principles.md) is the maintained Double FW specialist interpretation; [Cognitive science evidence register](https://github.com/Double-FW/Cognitive-UX-Design/blob/main/Cognitive_Science_Evidence_Register.md) distinguishes behavioural evidence, mechanism research and proposed UX implications. [W3C: Making Content Usable for People with Cognitive and Learning Disabilities](https://www.w3.org/TR/coga-usable/) provides supplemental web design patterns beyond normative WCAG. These sources support consistency, recognition, clarity, recovery and control, not universal memory limits or a diagnosis inferred from behaviour.
