def execute_rules(data, rules, depth, max_depth):
    if depth > max_depth:
        raise RecursionError()

    errors = []

    for rule in rules:
        field = rule["field"]
        condition = rule["condition"]
        action = rule["action"]

        value = data.get(field)

        context = {"value": value}

        try:
            result = eval(condition, {}, context)
        except Exception:
            errors.append(f"Invalid condition in rule {rule['id']}")
            continue

        if action == "validate" and not result:
            errors.append(f"Rule {rule['id']} failed for field {field}")

    return data, errors
