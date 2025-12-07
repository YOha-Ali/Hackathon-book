<!--
Version change: 1.0.0 (initial creation)
List of modified principles: All principles, standards, rules, constraints, security/ethics, and success criteria were added/defined.
Added sections: Key Standards, Citation & Source Rules, Writing Quality Standards, Constraints, Security & Ethics, Success Criteria.
Removed sections: None (template placeholders were filled).
Templates requiring updates:
- .specify/templates/plan-template.md (⚠ pending - requires user to integrate constitution principles into "Constitution Check" section)
- .specify/templates/spec-template.md (⚠ pending - requires user to consider constitution principles during spec creation)
- .specify/templates/tasks-template.md (⚠ pending - requires user to consider constitution principles during task creation)
- .gemini/commands/sp.adr.toml (✅ updated)
- .gemini/commands/sp.analyze.toml (✅ updated)
- .gemini/commands/sp.checklist.toml (✅ updated)
- .gemini/commands/sp.clarify.toml (✅ updated)
- .gemini/commands/sp.constitution.toml (✅ updated)
- .gemini/commands/sp.git.commit_pr.toml (✅ updated)
- .gemini/commands/sp.implement.toml (✅ updated)
- .gemini/commands/sp.phr.toml (✅ updated)
- .gemini/commands/sp.plan.toml (✅ updated)
- .gemini/commands/sp.specify.toml (✅ updated)
- .gemini/commands/sp.tasks.toml (✅ updated)
Follow-up TODOs:
- Manually create/update README.md and/or docs/quickstart.md to reflect the new constitution if these files exist or are planned.
-->
# AI/Spec-Driven Book Creation using Spec-Kit Plus, Claude Code, Docusaurus, and GitHub Pages Constitution

## Core Principles

### I. Specification-first development
No content is developed or published without an approved specification.

### II. Accuracy
All technical claims and content must be thoroughly verified through official documentation and authoritative technical sources.

### III. Clarity
Content must be easily understandable and accessible to developers, students, and AI builders.

### IV. Practical, implementation-focused explanations
Focus on providing actionable and practical guidance for implementation rather than theoretical discussions.

### V. Reproducibility
All stated steps, commands, configurations, and examples must be repeatable and verifiable in target environments.

### VI. Open-source alignment and transparency
All project assets and workflows will adhere to open-source principles, promoting transparency and community contribution.

### VII. Automation-first mindset
Prioritize the use of AI tools and automation to streamline development, content generation, and deployment processes.

## Key Standards

*   All technical claims must be traceable to official documentation or verified community sources.
*   All CLI commands mentioned must be tested or logically verifiable.
*   All architectures must follow modern best practices for the specified technologies.
*   Documentation must adhere to Docusaurus standards for structure, presentation, and functionality.
*   Deployment processes must follow GitHub Pages official workflow for reliability and maintainability.
*   Final output must contain no placeholder content.
*   Avoid the use of hallucinated tools, commands, or APIs; all references must be to existing, verifiable entities.

## Citation & Source Rules

*   **Citation format**: GitHub-style Markdown references.
*   **Source types**:
    *   Official documentation (primary)
    *   GitHub repositories
    *   Verified technical blogs
*   **AI claims**: Must be backed by tooling documentation when possible.

## Writing Quality Standards

*   **Target audience**: Developers, students, indie hackers, AI engineers.
*   **Writing clarity**: Aim for a Flesch-Kincaid grade level of 9–11.
*   **Tone**: Professional, practical, and builder-focused.
*   **Content**: Avoid unnecessary academic fluff; be concise and direct.

## Constraints

*   **Platform**: Docusaurus for documentation generation.
*   **Hosting**: GitHub Pages for static site deployment.
*   **Source control**: GitHub for version control and collaboration.
*   **Tooling**: Spec-Kit Plus and Claude Code are the primary AI/development tools.
*   **Format**: Markdown-first documentation.
*   **Examples**: All examples must provide OS-specific instructions where required (Windows/Linux/Mac).

## Security & Ethics

*   No leaked credentials or API keys will be present in the codebase or documentation.
*   No unsafe automation practices will be implemented.
*   No dark-pattern deployment methods will be employed.

## Success Criteria

*   The book builds successfully with Docusaurus without errors.
*   The book deploys successfully to GitHub Pages.
*   Readers can:
    *   Understand Spec-Kit Plus clearly.
    *   Apply AI-driven specification workflows effectively.
    *   Use Claude Code effectively.
    *   Fully deploy their own documentation site based on the provided guidance.
*   All workflows are reproducible from a clean machine setup.
*   Zero broken commands, links, or configurations within the published content.

## Governance

This constitution serves as the foundational document for project principles and practices.
Amendments require a documented proposal, review, and approval by the project maintainers,
including a migration plan for affected artifacts. All proposed changes will follow semantic
versioning guidelines: MAJOR for breaking changes, MINOR for new features/significant
expansions, and PATCH for non-semantic fixes. Compliance with these principles
is subject to continuous review during code and content reviews.

**Version**: 1.0.0 | **Ratified**: 2025-12-06 | **Last Amended**: 2025-12-06
