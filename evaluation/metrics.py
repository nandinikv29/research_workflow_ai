import re

def keyword_coverage(
    text,
    concepts
):

    text = text.lower()

    matched = sum(
        concept.lower() in text
        for concept in concepts
    )

    return matched / len(concepts)



def section_coverage(
    text,
    required_sections
):

    text = text.lower()

    matched = sum(
        section.lower() in text
        for section in required_sections
    )

    return matched / len(required_sections)



def citation_presence(text):

    patterns = [
        "source:",
        "url:",
        "references"
    ]

    matched = sum(
        p in text.lower()
        for p in patterns
    )

    return matched / len(patterns)



def hallucination_risk(text):

    risky_phrases = [
        "revolutionary",
        "guarantees",
        "always",
        "perfect",
        "completely eliminates"
    ]

    found = sum(
        p.lower() in text.lower()
        for p in risky_phrases
    )

    return 1 - (found / len(risky_phrases))