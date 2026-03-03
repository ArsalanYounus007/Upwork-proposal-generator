from src.prompts.upwork import build_proposal_prompts as _upwork_proposal
from src.prompts.upwork import build_gap_analysis_prompts as _upwork_gaps

_PLATFORMS = {
    "upwork": (_upwork_proposal, _upwork_gaps),
}

SUPPORTED_PLATFORMS = list(_PLATFORMS.keys())


def get_prompts(platform: str):
    """
    Return (build_proposal_prompts, build_gap_analysis_prompts) for the given platform.

    Each function has signature: (cv_text: str, jd_text: str) -> tuple[str, str]
    """
    if platform not in _PLATFORMS:
        supported = ", ".join(f"'{p}'" for p in _PLATFORMS)
        raise ValueError(f"Unknown platform '{platform}'. Supported: {supported}.")
    return _PLATFORMS[platform]
