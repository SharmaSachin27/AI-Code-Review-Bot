from prompts.review_prompt import SYSTEM_PROMPT

from services.gemini_service import (
    generate_response
)

from services.gitlab_service import (
    get_merge_request_changes
)


def review_diff(diff: str):

    prompt = f"""
{SYSTEM_PROMPT}

Code Changes:

{diff}
"""

    return generate_response(prompt)


def review_merge_request(
    mr_iid: int
):

    changes = get_merge_request_changes(
        mr_iid
    )

    full_diff = ""

    for change in changes["changes"]:

        full_diff += f"\nFILE: {change['new_path']}\n"

        full_diff += (
            change.get(
                "diff",
                ""
            )
        )

        full_diff += "\n"

    return review_diff(
        full_diff
    )