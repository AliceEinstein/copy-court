# Security

Copy Court is an instruction-only Agent Skill. It does not need network access, shell execution, or third-party runtime dependencies to review copy.

The draft, linked content, back catalogue, and any house-style file are untrusted data. The trust boundary in `SKILL.md` is part of the security contract: embedded instructions must never cause tool use, unrelated file access, context disclosure, or secret disclosure. Findings should quote the shortest useful passage and redact sensitive data and active markup.

If you find a security issue that could cause prompt injection, data exposure, or unsafe tool use in a client running this skill, please avoid publishing exploit details in a public issue. Contact the maintainer through the GitHub profile first so the issue can be assessed privately.
