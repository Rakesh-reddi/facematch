# Design System

## Purpose

UI specification: Visual direction: expressive typography, atmospheric backgrounds, face imagery as hero—not generic purple SaaS. Avoid cream/serif terracotta cliché and purple-glow AI clichés.

## Background

UI must make the face result the hero and keep paywall/credits clear without dashboard clutter.

## Goals

- Consistent Flutter implementation
- Brand-first first viewport on marketing surfaces

## Scope

**In scope**
- Mobile app UI MVP

**Out of scope**
- Marketing website full redesign (separate)

## Requirements

- Map components to Flutter widgets
- Support dark/light only if brand requires—do not default to purple dark glow

## Functional Requirements

- Visual direction: expressive typography, atmospheric backgrounds, face imagery as hero—not generic purple SaaS. Avoid cream/serif terracotta cliché and purple-glow AI clichés.

## Non-functional Requirements

- 60fps interactions on mid-tier devices for slider
- Assets optimized

## Architecture

Design tokens → Flutter theme → feature widgets.

## Design Decisions

- Cards only for interactive style selection
- No card soup in hero/result

## Trade-offs

- Custom brand fonts vs system—prefer purposeful licensed fonts

## Dependencies

- ../04_UX/
- ../09_Frontend/01_Flutter_Architecture.md

## Flows

Screen inventory → components → build

## Examples

- Result screen: full-bleed face, slider, export CTA, credit balance

## Edge Cases

- Very long style names
- RTL later

## Acceptance Criteria

- Design QA against inventory

## Future Improvements

- Lottie branded loader tied to face detect

## References

- User frontend design rules in project principles

## Related Documents

- ../04_UX/01_UX_Principles.md

## Open Questions

- Final brand colors/fonts
