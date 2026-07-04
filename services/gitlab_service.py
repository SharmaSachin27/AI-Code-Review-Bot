import gitlab

from config.settings import (
    GITLAB_TOKEN,
    GITLAB_PROJECT_ID
)

gl = gitlab.Gitlab(
    "https://gitlab.com",
    private_token=GITLAB_TOKEN
)


project = gl.projects.get(
    int(GITLAB_PROJECT_ID)
)

def get_open_merge_requests():
    return project.mergerequests.list(
        state="opened",
        get_all=True
    )

def get_merge_request_changes(mr_iid: int):
    mr = project.mergerequests.get(mr_iid)

    return mr.changes()

def post_merge_request_comment(mr_iid: int, comment: str):
    mr = project.mergerequests.get(
        mr_iid
    )

    mr.notes.create(
        {
            "body": comment
        }
    )