# CLAUDE.md - AI Assistant Guidelines

This document provides comprehensive guidance for AI assistants working with this codebase.

## Repository Overview

**Repository:** Claude_test
**Owner:** SungwookYoon
**Status:** New/Initial Setup
**Last Updated:** 2025-11-30

This repository is in its initial setup phase. This CLAUDE.md file establishes foundational conventions and will be updated as the project evolves.

## Project Structure

```
Claude_test/
├── CLAUDE.md          # AI assistant guidelines (this file)
├── .git/              # Git version control
└── [future files]     # Project files to be added
```

## Development Workflow

### Branch Naming Conventions

- **Feature branches:** `claude/<descriptor>-<session-id>` (for AI-assisted development)
- **Main branch:** Primary development branch
- **Hotfix branches:** `hotfix/<issue-description>`
- **Release branches:** `release/<version>`

### Commit Message Guidelines

Follow conventional commit format:
```
<type>(<scope>): <short description>

[optional body]

[optional footer]
```

**Types:**
- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation changes
- `style`: Code style changes (formatting, no logic change)
- `refactor`: Code refactoring
- `test`: Adding or updating tests
- `chore`: Maintenance tasks

### Git Operations

1. **Always pull before making changes:**
   ```bash
   git pull origin <branch-name>
   ```

2. **Create feature branches from main:**
   ```bash
   git checkout -b feature/<name>
   ```

3. **Push with upstream tracking:**
   ```bash
   git push -u origin <branch-name>
   ```

## AI Assistant Guidelines

### Code Quality Standards

1. **Readability First:** Write clear, self-documenting code
2. **DRY Principle:** Don't Repeat Yourself - avoid code duplication
3. **KISS Principle:** Keep It Simple - avoid over-engineering
4. **Single Responsibility:** Each function/class should do one thing well

### Before Making Changes

1. **Read existing code** before modifying - understand context
2. **Check for existing patterns** - follow established conventions
3. **Verify dependencies** - ensure compatibility
4. **Consider edge cases** - handle errors gracefully

### Security Best Practices

- Never commit sensitive data (API keys, passwords, tokens)
- Use environment variables for configuration
- Validate all user inputs
- Follow OWASP security guidelines
- Avoid command injection, XSS, SQL injection vulnerabilities

### File Operations

- Prefer editing existing files over creating new ones
- Keep files focused and modular
- Use appropriate file extensions
- Maintain consistent formatting

## Testing Guidelines

### Test Requirements

- Write tests for new functionality
- Ensure existing tests pass before committing
- Test edge cases and error conditions
- Use descriptive test names

### Running Tests

```bash
# Commands will be added as test framework is configured
```

## Documentation Standards

- Keep documentation close to code
- Update CLAUDE.md when major changes occur
- Use clear, concise language
- Include examples where helpful

## Environment Setup

### Prerequisites

*(To be defined as project requirements are established)*

### Installation

```bash
# Clone the repository
git clone <repository-url>
cd Claude_test

# Setup steps to be added
```

## Configuration Files

| File | Purpose |
|------|---------|
| CLAUDE.md | AI assistant guidelines |
| *(more to be added)* | |

## Common Tasks

### Adding New Features

1. Create a feature branch
2. Implement the feature with tests
3. Update documentation if needed
4. Submit for review

### Fixing Bugs

1. Reproduce the issue
2. Identify root cause
3. Implement fix with regression test
4. Verify fix doesn't break existing functionality

## Troubleshooting

### Common Issues

*(To be documented as issues are encountered)*

## Contributing

1. Follow the coding standards outlined above
2. Write meaningful commit messages
3. Keep changes focused and atomic
4. Request review for significant changes

---

## Notes for AI Assistants

### Critical Reminders

1. **Never guess file contents** - always read before editing
2. **Don't over-engineer** - implement only what's requested
3. **Preserve existing patterns** - match the codebase style
4. **Test changes** - verify before committing
5. **Ask when uncertain** - clarify ambiguous requirements

### Context Loading

When starting work on this repository:
1. Read this CLAUDE.md file first
2. Explore the project structure
3. Check recent git history for context
4. Identify relevant configuration files

### Update This File

Keep this CLAUDE.md current by updating it when:
- Project structure changes significantly
- New conventions are established
- Development workflows are modified
- Important patterns emerge

---

*This document was created on 2025-11-30 and should be updated as the project evolves.*
