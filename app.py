from flask import Flask, render_template, request, Response
import requests

app = Flask(__name__)

TIKWM_API = "https://www.tikwm.com/api/"

@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    error = None
    if request.method == "POST":
        url = request.form.get("url")
        try:
            res = requests.post(TIKWM_API, data={"url": url})
            data = res.json()
            if "data" in data and data["data"]:
                result = data["data"]
            else:
                error = "Gagal mengambil data dari TikWM."
        except Exception as e:
            error = f"Terjadi error: {str(e)}"
    return render_template("index.html", result=result, error=error)


@app.route("/download_video")
def download_video():
    video_url = request.args.get("url")
    if not video_url:
        return "URL video tidak ditemukan", 400
    r = requests.get(video_url, stream=True)
    return Response(
        r.iter_content(chunk_size=8192),
        headers={
            "Content-Disposition": "attachment; filename=video_tiktok.mp4",
            "Content-Type": "video/mp4"
        }
    )


if __name__ == "__main__":
    app.run(debug=True)
