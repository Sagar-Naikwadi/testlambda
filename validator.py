def validate_request(data):
    required_fields = [
        "instance_type",
        "key_name",
        "subnet_id",
        "security_group_id"
    ]

    for field in required_fields:
        if field not in data:
            raise ValueError(f"Missing required field: {field}")
