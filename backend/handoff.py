"""Persist the assigned volunteer's latest reviewed or draft handoff on the repair."""
import json
from uuid import uuid4

from app import _request_body, _requests_table, _records_table, _response, _summarize, _validate_notes


def manage_handoff(method, request_id, volunteer, event):
    table = _requests_table()
    key = {"request_id": request_id}
    repair = table.get_item(Key=key, ConsistentRead=True).get("Item", {})
    if repair.get("volunteer_id") != volunteer:
        return _response(403, {"error": "Only the assigned volunteer can manage this handoff."})
    prior = repair.get("handoff", {})
    if method == "GET":
        return _response(200, {"handoff": prior or None})
    body = _request_body(event)
    if body.get("version") != prior.get("version"):
        return _response(409, {"error": "The handoff changed. Reopen it before saving."})
    if method == "POST":
        result = _records_table().query(
            KeyConditionExpression="request_id = :id AND begins_with(record_key, :prefix)",
            ExpressionAttributeValues={":id": request_id, ":prefix": "NOTE#"},
            ScanIndexForward=False, ConsistentRead=True, Limit=20,
        )
        entries = [str(note[field]) for note in reversed(result.get("Items", []))
                   for field in ("observations", "diagnostic_notes", "repair_steps") if note.get(field)]
        if not entries:
            return _response(400, {"error": "Save a repair note before generating a handoff."})
        # Keep the newest complete note fields within the model input budget.
        selected = []
        size = 0
        for entry in reversed(entries):
            if size + len(entry) > 11500 or len(selected) == 20:
                break
            selected.append(entry)
            size += len(entry)
        source = _validate_notes({"notes": list(reversed(selected)), "confirmed_facts": [repair["status"]]})
        response = _summarize(source)
        if response["statusCode"] != 200:
            return response
        summary = json.loads(response["body"])["summary"]
        status = "pending"
    else:
        summary = body.get("summary")
        status = body.get("review_status")
        if not prior or not isinstance(summary, str) or not 1 <= len(summary.strip()) <= 8000 or status not in ("pending", "approved"):
            return _response(400, {"error": "Generate a draft and enter 1 to 8000 characters before saving."})
    handoff = {"summary": summary.strip(), "service": "Amazon Bedrock", "review_status": status,
               "version": str(uuid4()), "updated_by": volunteer}
    values = {":volunteer": volunteer, ":handoff": handoff}
    condition = "attribute_not_exists(handoff)"
    if prior:
        values[":version"] = prior["version"]
        condition = "handoff.#ver = :version"
    try:
        table.update_item(Key=key, UpdateExpression="SET handoff = :handoff",
                          ConditionExpression="volunteer_id = :volunteer AND " + condition,
                          ExpressionAttributeValues=values,
                          **({"ExpressionAttributeNames": {"#ver": "version"}} if prior else {}))
    except table.meta.client.exceptions.ConditionalCheckFailedException:
        return _response(409, {"error": "The assignment or draft changed. Refresh and reopen the handoff."})
    return _response(200, {"handoff": handoff})
