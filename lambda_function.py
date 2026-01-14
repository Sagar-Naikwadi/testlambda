import json
import logging

from validator import validate_request
from ec2_manager import launch_ec2
from utils import response

logger = logging.getLogger()
logger.setLevel(logging.INFO)

def lambda_handler(event, context):
    logger.info("Request ID: %s", context.aws_request_id)
    logger.info("Incoming event: %s", json.dumps(event))

    try:
        body = json.loads(event.get("body", "{}"))

        validate_request(body)

        instance_info = launch_ec2(body)

        return response(
            200,
            "EC2 instance launched successfully",
            instance_info
        )

    except ValueError as ve:
        logger.warning("Validation error: %s", str(ve))
        return response(400, str(ve))

    except Exception as e:
        logger.error("Unhandled error", exc_info=True)
        return response(500, "Failed to launch EC2 instance")
