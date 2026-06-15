import os
from flask import Flask, render_template, request, jsonify
from anthropic import Anthropic

app = Flask(__name__)
client = Anthropic()


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/generate", methods=["POST"])
def generate():
    data = request.get_json()
    job_description = data.get("job_description", "").strip()
    resume_bullets = data.get("resume_bullets", "").strip()
    tone = data.get("tone", "professional")
    your_name = data.get("your_name", "").strip()

    if not job_description:
        return jsonify({"error": "Please paste the job description."}), 400
    if not resume_bullets:
        return jsonify({"error": "Please add your resume bullet points."}), 400

    tone_guidance = {
        "professional": "formal, confident, and polished — suitable for corporate or enterprise roles",
        "conversational": "warm, direct, and human — suitable for startups or creative companies",
        "concise": "tight and punchy, under 250 words — every sentence earns its place",
    }

    name_line = f"The applicant's name is {your_name}." if your_name else "Do not include a name in the salutation."

    prompt = f"""You are an expert career coach writing a cover letter on behalf of a job applicant.

JOB DESCRIPTION:
{job_description}

APPLICANT'S RESUME BULLET POINTS:
{resume_bullets}

TONE: {tone_guidance.get(tone, tone_guidance["professional"])}

{name_line}

Write a compelling cover letter that:
- Opens with a strong hook that shows genuine interest in this specific role
- Connects 2-3 of the applicant's strongest bullet points directly to the job requirements
- Avoids generic phrases like "I am writing to express my interest" or "I believe I am a great fit"
- Closes with a confident, specific call to action
- Uses the requested tone throughout
- Is 3-4 paragraphs, no longer than 350 words

Return only the cover letter text itself — no subject line, no commentary, no markdown. Start directly with the opening paragraph."""

    message = client.messages.create(
        model="claude-opus-4-6",
        max_tokens=1024,
        messages=[{"role": "user", "content": prompt}]
    )

    letter = message.content[0].text.strip()
    word_count = len(letter.split())

    return jsonify({"letter": letter, "word_count": word_count})


if __name__ == "__main__":
    app.run(debug=True)
