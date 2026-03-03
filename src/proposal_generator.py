import logging

from src.llm_providers.base import BaseLLMProvider
from src.prompts import get_prompts

logger = logging.getLogger(__name__)


def generate(cv_text: str, jd_text: str, provider: BaseLLMProvider, platform: str = "upwork") -> dict:
    """
    Generate a proposal and gap analysis for the given CV and job description.

    Args:
        platform: Target platform key (e.g. 'upwork'). Controls which prompt templates are used.

    Returns:
        {
            "proposal": str,
            "gaps": str,
        }
    """
    build_proposal, build_gap = get_prompts(platform)

    logger.info("Generating with provider: %s", type(provider).__name__)

    sys_p, user_p = build_proposal(cv_text, jd_text)
    proposal = provider.complete(sys_p, user_p)
    logger.info("Proposal response (%d chars): %s", len(proposal or ""), (proposal or "")[:300])

    sys_g, user_g = build_gap(cv_text, jd_text)
    gaps = provider.complete(sys_g, user_g)
    logger.info("Gap analysis response (%d chars): %s", len(gaps or ""), (gaps or "")[:300])

    return {"proposal": proposal, "gaps": gaps}
