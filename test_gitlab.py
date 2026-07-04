from services.gitlab_service import (
    get_open_merge_requests,
    post_merge_request_comment
)

from services.review_service import (
    review_merge_request
)


def main():

    merge_requests = get_open_merge_requests()

    print(f"Found {len(merge_requests)} open MR(s)")

    if not merge_requests:
        print("No open merge requests found.")
        return

    mr = merge_requests[0]

    print(
        f"Reviewing MR #{mr.iid}: {mr.title}"
    )

    review = review_merge_request(
        mr.iid
    )

    print("\n" + "=" * 80)
    print("AI REVIEW")
    print("=" * 80)
    print(review)

    # Uncomment when ready
    # post_merge_request_comment(
    #     mr.iid,
    #     f"# 🤖 AI Code Review\n\n{review}"
    # )

    print("\nReview completed.")


if __name__ == "__main__":
    main()
