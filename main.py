# app.py
from flask import Flask, request, jsonify, send_from_directory
from questions import QUESTION_BANK
from utils import new_interview_id, save_transcript
from evaluator import check_objective_answer, llm_score_open_answer
import os
import json
from datetime import datetime

app = Flask(__name__, static_folder="frontend", static_url_path="/")

# in-memory store: interview_id -> state
INTERVIEWS = {}

@app.route("/")
def index():
    return send_from_directory(app.static_folder, "index.html")

@app.route("/api/start", methods=["POST"])
def start():
    body = request.json or {}
    name = body.get("name", "Candidate")
    interview_id = new_interview_id()
    # create state
    state = {
        "id": interview_id,
        "candidate_name": name,
        "started_at": datetime.utcnow().isoformat() + "Z",
        "current_index": 0,
        "questions": QUESTION_BANK,
        "responses": []
    }
    INTERVIEWS[interview_id] = state
    return jsonify({"interview_id": interview_id, "first_question": QUESTION_BANK[0]["prompt"]})

@app.route("/api/next", methods=["POST"])
def next_q():
    body = request.json or {}
    interview_id = body.get("interview_id")
    answer = body.get("answer", "")
    if interview_id not in INTERVIEWS:
        return jsonify({"error": "invalid interview id"}), 400
    state = INTERVIEWS[interview_id]
    idx = state["current_index"]
    question = state["questions"][idx]
    # evaluate answer
    score=0; note=""
    if question["type"] == "objective":
        score, note = check_objective_answer(answer, question["sample_answer"])
    else:
        rubric = "Assess correctness, completeness, clarity. 1. correct key concepts; 0.5 partial; 0 incorrect."
        score, note = llm_score_open_answer(answer, question["sample_answer"], rubric)

    resp_record = {
        "question_id": question["id"],
        "prompt": question["prompt"],
        "answer": answer,
        "score_fraction": score,
        "note": note,
        "points": question["points"],
    }
    state["responses"].append(resp_record)

    # advance
    state["current_index"] += 1
    if state["current_index"] >= len(state["questions"]):
        # finalize: compute total score
        total_points = sum(q["points"] for q in state["questions"])
        earned = sum(r["score_fraction"] * r["points"] for r in state["responses"])
        percent = round(earned / total_points * 100, 2)
        report = {
            "interview_id": interview_id,
            "candidate_name": state["candidate_name"],
            "started_at": state["started_at"],
            "finished_at": datetime.utcnow().isoformat() + "Z",
            "total_points": total_points,
            "earned_points": earned,
            "percent": percent,
            "responses": state["responses"]
        }
        # persist
        save_transcript(interview_id, report)
        # cleanup
        INTERVIEWS.pop(interview_id, None)
        return jsonify({"finished": True, "report": report})
    else:
        next_prompt = state["questions"][state["current_index"]]["prompt"]
        return jsonify({"finished": False, "next_question": next_prompt, "last_eval": resp_record})

@app.route("/api/transcript/<interview_id>", methods=["GET"])
def get_transcript(interview_id):
    # load from transcripts folder if exists
    path = os.path.join(os.path.dirname(__file__), "transcripts", f"{interview_id}.json")
    if os.path.exists(path):
        with open(path, "r", encoding="utf-8") as f:
            return jsonify(json.load(f))
    # check in-memory
    if interview_id in INTERVIEWS:
        return jsonify(INTERVIEWS[interview_id])
    return jsonify({"error":"not found"}), 404

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=True)
