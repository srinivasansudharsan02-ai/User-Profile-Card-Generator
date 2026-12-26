from flask import Flask, render_template, request, jsonify
from urllib.parse import urlparse

app = Flask(__name__)

MAX_BIO_LENGTH = 300


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/profile", methods=["POST"])
def create_profile():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "Please send profile details as JSON."}), 400

    name = data.get("name")
    bio = data.get("bio")
    image_url = data.get("image_url")

    errors = {}

    if not isinstance(name, str) or not name.strip():
        errors["name"] = "Name is required."
    elif len(name.strip()) > 80:
        errors["name"] = "Name must be 80 characters or fewer."

    if not isinstance(bio, str) or not bio.strip():
        errors["bio"] = "Bio is required."
    elif len(bio.strip()) > MAX_BIO_LENGTH:
        errors["bio"] = f"Bio must be {MAX_BIO_LENGTH} characters or fewer."

    if not isinstance(image_url, str) or not image_url.strip():
        errors["image_url"] = "Image URL is required."
    else:
        parsed_url = urlparse(image_url.strip())
        if (not image_url.strip().startswith("https://")
                or parsed_url.scheme != "https"
                or not parsed_url.netloc):
            errors["image_url"] = "Image URL must be a valid HTTPS URL starting with https://."

    if errors:
        return jsonify({"errors": errors}), 400

    profile = {
        "name": name.strip(),
        "bio": bio.strip(),
        "image_url": image_url.strip()
    }
    return jsonify(profile), 200


if __name__ == "__main__":
    app.run(debug=True)
