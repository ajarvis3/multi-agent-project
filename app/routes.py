from flask import Blueprint, jsonify, request

from .agents import get_agent

main = Blueprint("main", __name__)


@main.route("/health", methods=["GET"])
def health():
    """Simple health-check endpoint."""
    return jsonify({"status": "ok"})


@main.route("/query", methods=["POST"])
def query():
    """
    Run the agent against a user-supplied prompt.

    Request body (JSON):
        { "input": "<your question here>" }

    Response (JSON):
        { "output": "<agent answer>" }
    """
    data = request.get_json(force=True)
    user_input = data.get("input", "").strip()

    if not user_input:
        return jsonify({"error": "The 'input' field is required."}), 400

    result = get_agent().invoke({"input": user_input})

    return jsonify({"output": result.get("output", "")})
