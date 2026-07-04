from fastapi import (
    APIRouter,
    Request
)

from services.review_service import (
    review_merge_request
)

from services.gitlab_service import (
    post_merge_request_comment
)

router = APIRouter()


@router.post("/webhook/gitlab")
async def gitlab_webhook(
    request: Request
):

    payload = await request.json()

    print("Webhook received")

    if payload.get(
        "object_kind"
    ) != "merge_request":

        return {
            "message": "ignored"
        }

    mr_iid = payload[
        "object_attributes"
    ]["iid"]

    review = review_merge_request(
        mr_iid
    )

    comment = f"""
# 🤖 AI Code Review

{review}
"""

    post_merge_request_comment(
        mr_iid,
        comment
    )

    return {
        "message": "review completed"
    }