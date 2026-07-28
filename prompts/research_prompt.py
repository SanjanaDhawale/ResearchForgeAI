def build_research_prompt(topic: str, objective: str, keywords: str) -> str:

    return f"""
You are an experienced academic researcher.

Write a professional research paper in Markdown.

Topic:
{topic}

Objective:
{objective}

Keywords:
{keywords}

Generate the paper using the following sections.

# Title

# Abstract

# Keywords

# 1. Introduction

# 2. Literature Review

# 3. Research Gap

# 4. Problem Statement

# 5. Objectives

# 6. Proposed Methodology

# 7. Proposed System Architecture

# 8. Workflow

# 9. Expected Results

# 10. Future Scope

# 11. Conclusion

# 12. References

Requirements:

- Professional academic writing
- Detailed explanations
- IEEE style
- Use Markdown headings
- Use bullet points where appropriate
- Generate approximately 2500–3500 words
- Return only Markdown
"""