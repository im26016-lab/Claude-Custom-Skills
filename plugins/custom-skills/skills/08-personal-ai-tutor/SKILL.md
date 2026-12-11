---
name: "personal-ai-tutor"
description: "Comprehensive Personal AI Tutor skill that teaches subjects, creates adaptive quizzes, identifies learning weaknesses, and provides personalized learning paths."
version: "1.0.0"
author: "JARVIS"
category: "education"
tags: [tutor, learning, quiz, adaptive, education, ai-tutor]
---

# Personal AI Tutor

A complete personal AI tutoring system that teaches any subject, generates adaptive quizzes, identifies knowledge gaps, tracks progress, and creates personalized learning paths.

## Capabilities

- **Subject Teaching**: Interactive lessons with explanations, examples, and practice problems
- **Quiz Generation**: Adaptive quizzes that adjust difficulty based on performance
- **Weakness Analysis**: Identifies specific knowledge gaps and misconceptions
- **Progress Tracking**: Monitors learning velocity, retention, and mastery levels
- **Personalized Paths**: Creates custom learning sequences based on goals and weaknesses
- **Spaced Repetition**: Schedules reviews for optimal long-term retention
- **Multi-format Support**: Text, code, math, diagrams, and interactive exercises

## Installation

```bash
# 1. Copy to skills directory
cp -r personal-ai-tutor ~/.claude/skills/

# 2. Install Python dependencies
pip install -r personal-ai-tutor/requirements.txt --break-system-packages

# 3. Verify installation
python personal-ai-tutor/scripts/verify_install.py

# 4. Test with demo
python personal-ai-tutor/scripts/create_demo.py --output ~/tutor_session.json
```

## Quick Start

### Start a Tutoring Session
```bash
tutor start --subject mathematics --topic calculus --level intermediate
```

### Generate a Quiz
```bash
tutor quiz --subject physics --topic mechanics --difficulty adaptive --count 15
```

### Analyze Weaknesses
```bash
tutor analyze --subject chemistry --topic organic --session-id abc123
```

### Get a Learning Path
```bash
tutor path --goal "master machine learning" --timeline "3 months" --hours-per-week 10
```

### Review Session (Spaced Repetition)
```bash
tutor review --due-only
```

## Commands

| Command | Description |
|---------|-------------|
| `tutor teach <subject> <topic>` | Start interactive lesson |
| `tutor quiz <subject> <topic>` | Generate adaptive quiz |
| `tutor analyze <subject> <topic>` | Identify weaknesses |
| `tutor path <goal>` | Create learning path |
| `tutor review` | Spaced repetition review |
| `tutor progress` | Show progress dashboard |
| `tutor export` | Export learning data |

## Architecture

```
personal-ai-tutor/
├── SKILL.md                 # This file
├── config.json              # Configuration
├── scripts/
│   ├── tutor_engine.py      # Core tutoring logic
│   ├── quiz_generator.py    # Adaptive quiz generation
│   ├── weakness_analyzer.py # Knowledge gap analysis
│   ├── progress_tracker.py  # Progress monitoring
│   ├── learning_path.py     # Personalized path creation
│   └── spaced_repetition.py # Review scheduling
├── templates/
│   ├── subjects/            # Subject-specific templates
│   ├── lessons/             # Lesson templates
│   ├── quizzes/             # Quiz templates
│   └── reports/             # Report templates
├── tests/
│   ├── test_tutor_engine.py
│   ├── test_quiz_generator.py
│   ├── test_weakness_analyzer.py
│   └── test_integration.py
├── data/
│   ├── subjects/            # Subject knowledge bases
│   └── progress.db          # SQLite progress database
└── docs/
    ├── INSTALLATION.md
    ├── USAGE.md
    ├── API.md
    └── EXAMPLES.md
```

## Core Modules

### tutor_engine.py
Main orchestration module that coordinates teaching sessions, manages context, and handles user interaction.

### quiz_generator.py
Generates adaptive quizzes using:
- Bloom's taxonomy for question levels
- Item Response Theory for difficulty calibration
- Spaced repetition integration
- Multiple question types (MCQ, short answer, coding, proof)

### weakness_analyzer.py
Analyzes performance data to identify:
- Knowledge gaps by topic/subtopic
- Misconception patterns
- Retention decay rates
- Optimal review timing

### progress_tracker.py
Tracks:
- Mastery levels per concept
- Learning velocity
- Quiz scores over time
- Time spent per topic
- Retention metrics

### learning_path.py
Creates personalized learning sequences using:
- Prerequisite dependency graphs
- Goal decomposition
- Time allocation optimization
- Milestone setting

### spaced_repetition.py
Implements SM-2 algorithm for optimal review scheduling.

## Data Models

### Subject
```python
{
  "id": "mathematics",
  "name": "Mathematics",
  "topics": ["algebra", "calculus", "statistics"],
  "prerequisites": {},
  "difficulty_curve": "progressive"
}
```

### Lesson
```python
{
  "id": "calc-derivatives-001",
  "subject": "mathematics",
  "topic": "calculus",
  "subtopic": "derivatives",
  "level": "intermediate",
  "objectives": ["understand limit definition", "apply power rule"],
  "content": {...},
  "exercises": [...],
  "estimated_time": 45
}
```

### Quiz
```python
{
  "id": "quiz-abc123",
  "subject": "physics",
  "topic": "mechanics",
  "difficulty": "adaptive",
  "questions": [...],
  "time_limit": 30,
  "adaptive": true
}
```

### UserProgress
```python
{
  "user_id": "user-001",
  "subject": "mathematics",
  "topic": "calculus",
  "mastery": 0.75,
  "quiz_scores": [0.6, 0.7, 0.8, 0.75],
  "weaknesses": ["chain rule", "implicit differentiation"],
  "last_review": "2024-01-15",
  "next_review": "2024-01-22"
}
```

## Extending the Skill

### Adding a New Subject
1. Create subject knowledge base in `data/subjects/<subject>.json`
2. Add lesson templates in `templates/lessons/<subject>/`
3. Add quiz templates in `templates/quizzes/<subject>/`
4. Register subject in `config.json`

### Custom Question Types
Extend `quiz_generator.py` with new question type handlers:
```python
class CustomQuestionType(QuestionType):
    def generate(self, context): ...
    def validate(self, answer): ...
    def explain(self, answer): ...
```

## API Reference

### TutorEngine
```python
engine = TutorEngine(config)
session = engine.start_session(subject, topic, level)
lesson = engine.get_lesson(session, objective)
result = engine.submit_answer(session, answer)
```

### QuizGenerator
```python
generator = QuizGenerator(config)
quiz = generator.create_quiz(subject, topic, difficulty, count)
result = generator.grade_quiz(quiz, answers)
analysis = generator.analyze_performance(quiz, answers)
```

### WeaknessAnalyzer
```python
analyzer = WeaknessAnalyzer(progress_db)
gaps = analyzer.identify_gaps(subject, topic)
misconceptions = analyzer.detect_misconceptions(answers)
recommendations = analyzer.get_recommendations(gaps)
```

## Testing

Run all tests:
```bash
python -m pytest tests/ -v
```

Run specific test module:
```bash
python -m pytest tests/test_quiz_generator.py -v
```

## Example Session

```
$ tutor teach mathematics calculus --level intermediate

🎓 Personal AI Tutor - Calculus: Derivatives
=============================================

Lesson 1: Understanding Derivatives
-----------------------------------
The derivative measures how a function changes as its input changes.
Think of it as the "instantaneous rate of change" or the slope of the tangent line.

Key Concept: Limit Definition
f'(x) = lim(h→0) [f(x+h) - f(x)] / h

Example: f(x) = x²
f'(x) = lim(h→0) [(x+h)² - x²] / h
      = lim(h→0) [x² + 2xh + h² - x²] / h
      = lim(h→0) [2xh + h²] / h
      = lim(h→0) [2x + h] = 2x

💡 Practice Problem: Find the derivative of f(x) = 3x³ - 2x + 5
Your answer: 9x² - 2
✅ Correct! The power rule: d/dx[xⁿ] = n·xⁿ⁻¹

Ready for the next concept? (y/n): y
```

## Known Limitations

- Requires Python 3.8+
- SQLite for progress storage (not distributed)
- Subject knowledge bases need manual curation
- No built-in LLM integration (uses local templates)
- Offline-only operation

## Future Enhancements

- [ ] LLM integration for dynamic content generation
- [ ] Multi-user support with authentication
- [ ] Web dashboard for progress visualization
- [ ] Mobile app companion
- [ ] Collaborative learning features
- [ ] Voice interaction support
- [ ] Integration with Anki/flashcard apps

## License

MIT License - Feel free to modify and distribute.

## Support

For issues, feature requests, or contributions, visit the project repository.