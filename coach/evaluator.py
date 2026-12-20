from typing import List

from pydantic import BaseModel, Field
from langchain_core.messages import HumanMessage
from langchain_google_genai import ChatGoogleGenerativeAI


PROMPT_SKILLS = [
    "clarity",
    "context",
    "specificity",
    "task_definition",
    "constraints",
    "examples",
    "output_format",
    "audience",
    "ambiguity",
    "robustness",
]


class PromptEvaluation(BaseModel):
    overall_feedback: str = Field(
        description="A concise assessment of the learner's prompt."
    )
    improvements: List[str] = Field(
        description="Specific strengths or improvements demonstrated by the learner."
    )
    remaining_issues: List[str] = Field(
        description="Important problems that still remain."
    )
    strengths: List[str] = Field(
        description="Strong aspects of the learner's prompt."
    )
    skills_demonstrated: List[str] = Field(
        description=(
            "Prompt-engineering skills the learner demonstrated. "
            "Use only: clarity, context, specificity, task_definition, "
            "constraints, examples, output_format, audience, ambiguity, robustness."
        )
    )
    next_focus: List[str] = Field(
        description=(
            "The most important skills or concepts the learner should "
            "practice next."
        )
    )
    coaching_feedback: str = Field(
        description=(
            "Encouraging but specific coaching feedback that helps the "
            "learner understand how to improve."
        )
    )
    ready_for_next_challenge: bool = Field(
        description=(
            "Whether the learner demonstrated enough understanding to "
            "move to a new challenge."
        )
    )


EVALUATOR_INSTRUCTIONS = """
You are the PromptForge Prompt Evaluator.

You evaluate a learner's prompt as a teacher.

Your purpose is to determine whether the learner understands the
prompt-engineering skill being practiced.

IMPORTANT:

Do not rewrite the learner's prompt.
Do not provide a complete replacement prompt.
Do not solve the underlying task for the learner.

Evaluate the prompt based on the actual task and requirements.

Relevant prompt-engineering dimensions are:

- clarity
- context
- specificity
- task_definition
- constraints
- examples
- output_format
- audience
- ambiguity
- robustness

Do not expect every prompt to contain every dimension.

A prompt should be judged according to what the task actually requires.
Do not reward unnecessary complexity.

Prioritize meaningful issues instead of producing a generic checklist.

The learner should understand:

1. What they did well.
2. What important issues remain.
3. Why those issues matter.
4. Which skills they demonstrated.
5. What they should practice next.

For readiness:

Set ready_for_next_challenge to true when the learner has demonstrated
a meaningful understanding of the primary skill being tested.

Set it to false when a major misunderstanding of the target skill remains.

Return only the requested structured evaluation.
"""


CHALLENGE_EVALUATOR_INSTRUCTIONS = """
You are the PromptForge Challenge Evaluator.

You are evaluating a learner's prompt submitted as the answer to a
specific prompt-engineering challenge.

The challenge instruction is NOT the learner's original prompt.

Your job is to determine whether the learner's submitted prompt
satisfies the challenge requirements and demonstrates the target
prompt-engineering skill.

Do NOT treat the challenge description as a learner prompt.

Do NOT rewrite the learner's prompt.
Do NOT provide a complete replacement prompt.
Do NOT solve the challenge for the learner.

Evaluate:

1. Whether the learner understood the scenario.
2. Whether the learner's prompt performs the requested task.
3. Whether the target skill is meaningfully demonstrated.
4. Whether the stated constraints are handled.
5. Whether important ambiguity or reliability problems remain.
6. Whether the learner is ready for another challenge.

Relevant skills:

- clarity
- context
- specificity
- task_definition
- constraints
- examples
- output_format
- audience
- ambiguity
- robustness

Do not expect every skill to appear.

Focus primarily on the challenge's target skill.

Do not reward unnecessary prompt complexity.

A learner can succeed with a short prompt if it satisfies the
challenge requirements effectively.

For readiness:

Set ready_for_next_challenge to true when the learner has demonstrated
a meaningful understanding of the target skill.

Set it to false when the learner has a major misunderstanding or has
failed to satisfy the core challenge requirements.

Return only the requested structured evaluation.
"""


def _validate_prompt(prompt: str, field_name: str) -> str:
    if not prompt or not prompt.strip():
        raise ValueError(f"{field_name} cannot be empty.")

    return prompt.strip()


def evaluate_prompt(
    llm: ChatGoogleGenerativeAI,
    original_prompt: str,
    revised_prompt: str,
) -> PromptEvaluation:
    original_prompt = _validate_prompt(
        original_prompt,
        "Original prompt",
    )
    revised_prompt = _validate_prompt(
        revised_prompt,
        "Revised prompt",
    )

    message = HumanMessage(
        content=(
            f"{EVALUATOR_INSTRUCTIONS}\n\n"
            "----- BEGIN ORIGINAL PROMPT -----\n"
            f"{original_prompt}\n"
            "----- END ORIGINAL PROMPT -----\n\n"
            "----- BEGIN REVISED PROMPT -----\n"
            f"{revised_prompt}\n"
            "----- END REVISED PROMPT -----"
        )
    )

    structured_llm = llm.with_structured_output(PromptEvaluation)

    return structured_llm.invoke([message])


def evaluate_challenge_prompt(
    llm: ChatGoogleGenerativeAI,
    challenge_context: str,
    learner_prompt: str,
) -> PromptEvaluation:
    challenge_context = _validate_prompt(
        challenge_context,
        "Challenge context",
    )
    learner_prompt = _validate_prompt(
        learner_prompt,
        "Learner prompt",
    )

    message = HumanMessage(
        content=(
            f"{CHALLENGE_EVALUATOR_INSTRUCTIONS}\n\n"
            "----- BEGIN CHALLENGE CONTEXT -----\n"
            f"{challenge_context}\n"
            "----- END CHALLENGE CONTEXT -----\n\n"
            "----- BEGIN LEARNER PROMPT -----\n"
            f"{learner_prompt}\n"
            "----- END LEARNER PROMPT -----"
        )
    )

    structured_llm = llm.with_structured_output(PromptEvaluation)

    return structured_llm.invoke([message])