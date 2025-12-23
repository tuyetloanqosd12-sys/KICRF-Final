# Contributing to KICRF Crypto Track

Thank you for considering contributing to the KICRF Crypto Track project! This document provides guidelines for contributing to the project.

## 🎯 Code of Conduct

By participating in this project, you agree to maintain a respectful and inclusive environment for all contributors.

## 🚀 Getting Started

1. **Fork the Repository**: Click the "Fork" button on GitHub
2. **Clone Your Fork**: 
   ```bash
   git clone https://github.com/YOUR_USERNAME/KICRF.git
   cd KICRF
   ```
3. **Add Upstream Remote**:
   ```bash
   git remote add upstream https://github.com/FOMOwiki/KICRF.git
   ```
4. **Create a Branch**:
   ```bash
   git checkout -b feature/your-feature-name
   ```

## 💻 Development Setup

### Backend Setup
```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
# Edit .env with your configuration
```

### Frontend Setup
```bash
cd frontend
yarn install
cp .env.example .env
# Edit .env with your backend URL
```

### Running Locally
```bash
# Terminal 1 - Backend
cd backend
uvicorn server:app --reload --host 0.0.0.0 --port 8001

# Terminal 2 - Frontend
cd frontend
yarn start
```

## 📝 Making Changes

### Branch Naming Convention
- `feature/` - New features
- `fix/` - Bug fixes
- `docs/` - Documentation updates
- `refactor/` - Code refactoring
- `test/` - Test additions or modifications
- `chore/` - Maintenance tasks

Examples:
- `feature/add-email-notifications`
- `fix/registration-validation`
- `docs/update-api-documentation`

### Commit Message Guidelines

We follow the [Conventional Commits](https://www.conventionalcommits.org/) specification:

```
<type>(<scope>): <subject>

<body>

<footer>
```

**Types:**
- `feat`: A new feature
- `fix`: A bug fix
- `docs`: Documentation changes
- `style`: Code style changes (formatting, etc.)
- `refactor`: Code refactoring
- `test`: Adding or updating tests
- `chore`: Maintenance tasks

**Examples:**
```
feat(admin): add bulk delete for speakers

Add functionality to delete multiple speakers at once
from the admin panel.

Closes #123
```

```
fix(api): correct venue reveal logic

Fix issue where venue information wasn't updating
correctly when admin changed venue_revealed setting.

Fixes #456
```

### Code Style

#### Python (Backend)
- Follow [PEP 8](https://pep8.org/)
- Use type hints where appropriate
- Maximum line length: 100 characters
- Run linter before committing:
  ```bash
  cd backend
  ruff check .
  ```

#### JavaScript/React (Frontend)
- Follow [Airbnb JavaScript Style Guide](https://github.com/airbnb/javascript)
- Use functional components and hooks
- Use Prettier for formatting
- Run linter before committing:
  ```bash
  cd frontend
  yarn lint
  ```

### Testing

#### Backend Tests
```bash
cd backend
pytest
```

#### Frontend Tests
```bash
cd frontend
yarn test
```

**All new features must include tests!**

## 🔍 Pull Request Process

1. **Update Documentation**: Ensure README.md and other docs reflect your changes
2. **Add Tests**: Include unit/integration tests for new features
3. **Run Linters**: Make sure code passes linting
4. **Update Changelog**: Add entry to CHANGELOG.md (if exists)
5. **Create PR**: Submit pull request with clear description

### PR Title Format
```
<type>: Brief description of changes
```

Examples:
- `feat: Add email notification system`
- `fix: Resolve speaker image upload issue`

### PR Description Template
```markdown
## Description
Brief description of what this PR does.

## Type of Change
- [ ] Bug fix (non-breaking change which fixes an issue)
- [ ] New feature (non-breaking change which adds functionality)
- [ ] Breaking change (fix or feature that would cause existing functionality to not work as expected)
- [ ] Documentation update

## Related Issues
Closes #(issue number)

## How Has This Been Tested?
Describe the tests you ran and how to reproduce them.

## Screenshots (if applicable)
Add screenshots to demonstrate changes.

## Checklist
- [ ] My code follows the code style of this project
- [ ] I have performed a self-review of my own code
- [ ] I have commented my code, particularly in hard-to-understand areas
- [ ] I have made corresponding changes to the documentation
- [ ] My changes generate no new warnings
- [ ] I have added tests that prove my fix is effective or that my feature works
- [ ] New and existing unit tests pass locally with my changes
- [ ] Any dependent changes have been merged and published
```

## 🐛 Reporting Bugs

### Before Submitting
1. Check if the issue already exists
2. Try to reproduce the issue
3. Gather relevant information

### Bug Report Template
```markdown
**Describe the Bug**
A clear description of what the bug is.

**To Reproduce**
Steps to reproduce the behavior:
1. Go to '...'
2. Click on '....'
3. Scroll down to '....'
4. See error

**Expected Behavior**
A clear description of what you expected to happen.

**Screenshots**
If applicable, add screenshots.

**Environment**
- OS: [e.g., Ubuntu 22.04]
- Browser: [e.g., Chrome 120]
- Node Version: [e.g., 18.17.0]
- Python Version: [e.g., 3.11.0]

**Additional Context**
Add any other context about the problem.
```

## 💡 Suggesting Features

### Feature Request Template
```markdown
**Is your feature request related to a problem?**
A clear description of what the problem is.

**Describe the solution you'd like**
A clear description of what you want to happen.

**Describe alternatives you've considered**
A clear description of alternative solutions.

**Additional context**
Add any other context or screenshots.

**Implementation Ideas**
If you have ideas about implementation, share them here.
```

## 📚 Documentation

- Keep README.md up to date
- Update API documentation in code docstrings
- Add JSDoc comments for complex functions
- Include inline comments for complex logic

## 🔐 Security

If you discover a security vulnerability:
1. **DO NOT** open a public issue
2. Email the maintainers directly
3. Include detailed information about the vulnerability
4. Wait for confirmation before disclosing publicly

## 🎨 Design Guidelines

### UI/UX Principles
- **Mobile First**: Design for mobile, enhance for desktop
- **Accessibility**: Follow WCAG 2.1 guidelines
- **Consistency**: Use existing UI patterns
- **Performance**: Optimize images and animations
- **Dark Theme**: Maintain the cyberpunk aesthetic

### Color Palette
- Primary: `#00ffff` (Cyan)
- Secondary: `#ff5757` (Red)
- Background: `#000000` (Black)
- Text: `#ffffff` (White)
- Gray: `#808080` (Gray)

## 📦 Dependencies

### Adding New Dependencies

**Backend:**
```bash
cd backend
pip install <package>
pip freeze > requirements.txt
```

**Frontend:**
```bash
cd frontend
yarn add <package>
```

**Guidelines:**
- Check for existing alternatives first
- Consider package size and performance impact
- Ensure license compatibility (MIT preferred)
- Add justification in PR description

## 🔄 Keeping Your Fork Updated

```bash
git fetch upstream
git checkout main
git merge upstream/main
git push origin main
```

## ✅ Review Process

1. **Automated Checks**: CI/CD pipeline must pass
2. **Code Review**: At least one maintainer review required
3. **Testing**: All tests must pass
4. **Documentation**: All docs must be updated

## 🏆 Recognition

Contributors will be:
- Listed in project acknowledgments
- Mentioned in release notes
- Added to CONTRIBUTORS.md (if exists)

## 📞 Questions?

- Open a discussion on GitHub
- Check existing issues and discussions
- Contact maintainers

## 📄 License

By contributing, you agree that your contributions will be licensed under the MIT License.

---

**Thank you for contributing to KICRF Crypto Track! 🎉**
