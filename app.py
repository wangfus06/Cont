from flask import Flask, render_template, request
import os

from services.data_loader import load_data
from services.stowage_engine import generate_scenario
from services.rule_validator import validate_scenario
from services.stability_engine import calculate_stability

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER


@app.route("/", methods=["GET"])
def home():
    return render_template("upload.html")


@app.route("/upload", methods=["POST"])
def upload_file():
    file = request.files["file"]

    filepath = os.path.join(app.config["UPLOAD_FOLDER"], file.filename)
    file.save(filepath)

    df_container, df_position, df_hydro = load_data(filepath)

    df_result = generate_scenario(df_container, df_position)

    is_valid, message = validate_scenario(df_result, df_position)

    stability = calculate_stability(df_result, df_hydro)

    return render_template(
        "result.html",
        tables=[df_result.to_html(classes="table table-bordered")],
        message=message,
        stability=stability
    )


if __name__ == "__main__":
    app.run(debug=True)