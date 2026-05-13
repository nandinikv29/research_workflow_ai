from app.services.llm_service import llm

JUDGE_PROMPT = """
You are evaluating a generated technical research report.

Score the report from 1-10 for:

1. Technical Accuracy
2. Grounding Quality
3. Coherence
4. Hallucination Risk
5. Coverage Depth

Return ONLY valid JSON:

{
  "technical_accuracy": 0,
  "grounding_quality": 0,
  "coherence": 0,
  "hallucination_risk": 0,
  "coverage_depth": 0,
  "overall": 0
}
"""



def llm_evaluate(report):

    prompt = f"""
{JUDGE_PROMPT}

REPORT:
{report}
"""

    response = llm.invoke(prompt)

    return response.content