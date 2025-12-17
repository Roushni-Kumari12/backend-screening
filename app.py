from fastapi import FastAPI, HTTPException
from schema_validator import validate_schema
from rule_engine import execute_rules

app = FastAPI()

MAX_DEPTH = 5

@app.post("/validate")
def validate(payload: dict):
    try:
        schema = payload["schema"]
        rules = payload.get("rules", [])
        data = payload["data"]

        validated_data = validate_schema(schema, data)
        final_data, errors = execute_rules(
            validated_data, rules, depth=0, max_depth=MAX_DEPTH
        )

        if errors:
            return {"errors": errors}

        return {"validatedData": final_data}

    except KeyError as e:
        raise HTTPException(status_code=400, detail=f"Missing key: {e}")

    except RecursionError:
        return {"error": "Max evaluation depth reached"}
