import redis
import json

r = redis.Redis(host="localhost", port=6379, decode_responses=True)

def apply_operation(sheet_id, op):
    if op["type"] == "SET_CELL":
        r.hset(
            f"sheet:{sheet_id}:cells",
            op["cell"],
            op["value"]
        )

    r.incr(f"sheet:{sheet_id}:version")
    r.lpush(f"sheet:{sheet_id}:ops", json.dumps(op))
