import json
from .redis_store import r

def transform(op, old_op):
    """
    Transform op against old_op
    """
    if op["type"] == "SET_CELL" and old_op["type"] == "INSERT_ROW":
        if old_op["row"] <= op["row"]:
            op["row"] += 1
    return op


def transform_operation(sheet_id, op):
    """
    Transform incoming operation against concurrent ops
    """
    base_version = op.get("baseVersion", 0)
    current_version = int(r.get(f"sheet:{sheet_id}:version") or 0)

    ops_to_transform = current_version - base_version
    if ops_to_transform <= 0:
        return op

    old_ops = r.lrange(f"sheet:{sheet_id}:ops", 0, ops_to_transform - 1)

    for old_op in reversed(old_ops):
        op = transform(op, json.loads(old_op))

    return op
