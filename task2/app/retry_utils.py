from tenacity import (
    retry,
    wait_exponential,
    stop_after_attempt,
    retry_if_exception,
    before_sleep_log
)

import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)


def should_retry(exception):

    status_code = getattr(
        exception,
        "status_code",
        None
    )

    return (
        status_code == 429
        or (
            status_code is not None
            and 500 <= status_code < 600
        )
    )


def log_retry(retry_state):

    attempt = retry_state.attempt_number

    wait_time = retry_state.next_action.sleep

    logger.warning(
        f"Attempt {attempt} failed. "
        f"Waiting {wait_time:.2f} seconds before retry."
    )


retry_llm = retry(
    retry=retry_if_exception(should_retry),
    wait=wait_exponential(
        multiplier=1,
        min=1,
        max=10
    ),
    stop=stop_after_attempt(5),
    before_sleep=log_retry,
    reraise=True
)
