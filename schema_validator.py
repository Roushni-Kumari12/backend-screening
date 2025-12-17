def validate_schema(schema: dict, data: dict):
    fields = schema.get("fields", {})
    computed = schema.get("computed", {})

    validated = {}

    for field, field_type in fields.items():
        if field not in data:
            raise ValueError(f"Missing field: {field}")

        value = data[field]
        if field_type == "string" and not isinstance(value, str):
            raise ValueError(f"{field} must be string")
        if field_type == "number" and not isinstance(value, (int, float)):
            raise ValueError(f"{field} must be number")
        if field_type == "boolean" and not isinstance(value, bool):
            raise ValueError(f"{field} must be boolean")

        validated[field] = value

    # computed fields
    for key, template in computed.items():
        result = template
        for k, v in validated.items():
            result = result.replace(f"{{{{{k}}}}}", str(v))
        validated[key] = result.strip()

    return validated
